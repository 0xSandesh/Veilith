import requests
import socket
import whois
import dns.resolver
from bs4 import BeautifulSoup

class OSINTRecon:
    """
    Passive OSINT gatherer for authorized red team engagements.
    Only uses public information — no active scanning.
    """

    def __init__(self, domain: str):
        self.domain = domain
        self.headers = {"User-Agent": "Mozilla/5.0"}
        self.results = {}

    def run_all(self) -> dict:
        print(f"[*] Starting OSINT recon on {self.domain}")
        self.results["domain"] = self.domain
        self.results["whois"] = self.get_whois()
        self.results["dns"] = self.get_dns()
        self.results["emails"] = self.find_emails()
        self.results["metadata"] = self.get_site_metadata()
        self.results["subdomains"] = self.find_subdomains()
        self.results["spearphish_context"] = self.build_context()
        return self.results

    def get_whois(self) -> dict:
        try:
            w = whois.whois(self.domain)
            return {
                "registrar": w.registrar,
                "creation_date": str(w.creation_date),
                "expiration_date": str(w.expiration_date),
                "org": w.org,
                "country": w.country,
            }
        except Exception as e:
            return {"error": str(e)}

    def get_dns(self) -> dict:
        records = {}
        for rtype in ["A", "MX", "TXT", "NS"]:
            try:
                answers = dns.resolver.resolve(self.domain, rtype)
                records[rtype] = [str(r) for r in answers]
            except Exception:
                records[rtype] = []
        return records

    def find_emails(self) -> list:
        """Find emails from Hunter.io public search + site scrape"""
        emails = set()
        try:
            r = requests.get(f"https://{self.domain}", headers=self.headers, timeout=5)
            soup = BeautifulSoup(r.text, "html.parser")
            for tag in soup.find_all("a", href=True):
                if "mailto:" in tag["href"]:
                    email = tag["href"].replace("mailto:", "").strip()
                    if "@" in email:
                        emails.add(email)
        except Exception:
            pass

        try:
            query = f"site:{self.domain} email"
            r = requests.get(
                f"https://www.google.com/search?q={query}",
                headers=self.headers, timeout=5
            )
            soup = BeautifulSoup(r.text, "html.parser")
            text = soup.get_text()
            import re
            found = re.findall(r"[\w.-]+@" + self.domain.replace(".", r"\."), text)
            emails.update(found)
        except Exception:
            pass

        return list(emails)

    def get_site_metadata(self) -> dict:
        try:
            r = requests.get(f"https://{self.domain}", headers=self.headers, timeout=5)
            soup = BeautifulSoup(r.text, "html.parser")
            return {
                "title": soup.title.string if soup.title else "N/A",
                "description": (
                    soup.find("meta", {"name": "description"})["content"]
                    if soup.find("meta", {"name": "description"}) else "N/A"
                ),
                "keywords": (
                    soup.find("meta", {"name": "keywords"})["content"]
                    if soup.find("meta", {"name": "keywords"}) else "N/A"
                ),
                "technologies": self._detect_tech(r.text, dict(r.headers)),
            }
        except Exception as e:
            return {"error": str(e)}

    def _detect_tech(self, html: str, headers: dict) -> list:
        tech = []
        checks = {
            "WordPress": "wp-content",
            "React": "react",
            "Vue.js": "vue",
            "Angular": "ng-version",
            "Bootstrap": "bootstrap",
            "jQuery": "jquery",
            "Cloudflare": "cloudflare",
            "Nginx": "nginx",
            "Apache": "apache",
        }
        combined = html.lower() + str(headers).lower()
        for name, signature in checks.items():
            if signature.lower() in combined:
                tech.append(name)
        return tech

    def find_subdomains(self) -> list:
        """Passive subdomain discovery via crt.sh"""
        subdomains = set()
        try:
            r = requests.get(
                f"https://crt.sh/?q=%.{self.domain}&output=json",
                headers=self.headers, timeout=10
            )
            for entry in r.json():
                name = entry.get("name_value", "")
                for sub in name.split("\n"):
                    if self.domain in sub:
                        subdomains.add(sub.strip())
        except Exception:
            pass
        return list(subdomains)

    def build_context(self) -> dict:
        """Build spear-phishing context from gathered data"""
        meta = self.results.get("metadata", {})
        whois_data = self.results.get("whois", {})
        emails = self.results.get("emails", [])
        tech = meta.get("technologies", [])

        pretext = "Generic IT security alert"
        if "WordPress" in tech:
            pretext = "WordPress admin password reset"
        elif "Cloudflare" in tech:
            pretext = "Cloudflare security verification required"
        elif emails:
            pretext = "Corporate email account verification"

        return {
            "company": whois_data.get("org", "Unknown"),
            "site_title": meta.get("title", "N/A"),
            "technologies": tech,
            "emails_found": len(emails),
            "recommended_pretext": pretext,
            "suggested_sender": f"security@{self.domain}",
            "suggested_subject": f"[Action Required] Security verification for {self.domain}",
        }

