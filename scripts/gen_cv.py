"""Generate the two downloadable CVs (EN + FR) in modern single-column ATS style."""
import os

from fpdf import FPDF

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "cv")

# Segoe UI on Windows, Liberation Sans (metrically similar) elsewhere.
_FONT_CANDIDATES = [
    {
        "": r"C:\Windows\Fonts\segoeui.ttf",
        "B": r"C:\Windows\Fonts\segoeuib.ttf",
        "I": r"C:\Windows\Fonts\segoeuii.ttf",
    },
    {
        "": "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "B": "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "I": "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf",
    },
]
FONTS = next(f for f in _FONT_CANDIDATES if all(os.path.exists(p) for p in f.values()))

ACCENT = (185, 28, 28)       # red, matches the site
TEXT = (26, 26, 30)
MUTED = (95, 95, 105)
RULE = (222, 214, 214)

M = 14                       # page margin (mm)
W = 210 - 2 * M              # usable width


class CV(FPDF):
    def __init__(self):
        super().__init__(format="A4")
        self.set_margins(M, M, M)
        self.set_auto_page_break(True, margin=10)
        self.add_font("Main", "", FONTS[""])
        self.add_font("Main", "B", FONTS["B"])
        self.add_font("Main", "I", FONTS["I"])
        self.set_font("Main", "", 9)

    def header_block(self, name, title):
        self.set_fill_color(*ACCENT)
        self.rect(0, 0, 210, 1.6, "F")
        self.set_text_color(*TEXT)
        self.set_font("Main", "B", 22)
        self.cell(0, 9, name, new_x="LMARGIN", new_y="NEXT")
        self.set_font("Main", "B", 10.5)
        self.set_text_color(*ACCENT)
        self.cell(0, 5.5, title, new_x="LMARGIN", new_y="NEXT")
        self.ln(0.4)

    def links_line(self, items, size=8.6):
        """One line of contact parts; (text, url, highlight). URLs are clickable."""
        sep = "  |  "
        h = 4.3
        for i, (txt, url, hot) in enumerate(items):
            if i:
                self.set_font("Main", "", size)
                self.set_text_color(*MUTED)
                self.cell(self.get_string_width(sep), h, sep)
            if url:
                self.set_font("Main", "B" if hot else "", size)
                self.set_text_color(*ACCENT)
                self.cell(self.get_string_width(txt) + 0.5, h, txt, link=url)
            else:
                self.set_font("Main", "", size)
                self.set_text_color(*MUTED)
                self.cell(self.get_string_width(txt) + 0.5, h, txt)
        self.ln(h)

    def section(self, label):
        self.ln(0.7)
        y = self.get_y()
        self.set_fill_color(*ACCENT)
        self.rect(M, y + 1.3, 2.4, 2.4, "F")
        self.set_font("Main", "B", 9.6)
        self.set_text_color(*ACCENT)
        self.set_x(M + 4.4)
        self.cell(0, 4.6, label.upper(), new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(*RULE)
        self.set_line_width(0.3)
        y = self.get_y() + 0.4
        self.line(M, y, 210 - M, y)
        self.ln(0.8)

    def para(self, text, size=8.8, color=TEXT, lh=3.45):
        self.set_font("Main", "", size)
        self.set_text_color(*color)
        self.multi_cell(W, lh, text, new_x="LMARGIN", new_y="NEXT")

    def role(self, title, org, meta):
        self.set_font("Main", "B", 9.4)
        self.set_text_color(*TEXT)
        self.cell(self.get_string_width(title) + 1, 4.5, title)
        self.set_font("Main", "", 9.4)
        self.set_text_color(*ACCENT)
        self.cell(0, 4.5, "· " + org, new_x="LMARGIN", new_y="NEXT")
        self.set_font("Main", "I", 8.2)
        self.set_text_color(*MUTED)
        self.cell(0, 3.8, meta, new_x="LMARGIN", new_y="NEXT")
        self.ln(0.4)

    def bullet(self, text):
        self.set_font("Main", "", 8.8)
        self.set_text_color(*TEXT)
        self.cell(4, 3.45, "-")
        self.multi_cell(W - 4, 3.45, text, new_x="LMARGIN", new_y="NEXT")

    def proj(self, name, desc):
        self.set_font("Main", "", 8.8)
        self.set_text_color(*TEXT)
        self.multi_cell(W, 3.45, f"**{name}** {desc}", markdown=True,
                        new_x="LMARGIN", new_y="NEXT")
        self.ln(0.5)

    def pub(self, title, note, url=None, hot=False):
        self.set_font("Main", "", 8.8)
        self.set_text_color(*TEXT)
        self.cell(4, 3.45, "-")
        if url:
            self.set_font("Main", "B" if hot else "", 8.8)
            self.set_text_color(*ACCENT)
            tw = self.get_string_width(title) + 1
            self.cell(tw, 3.45, title, link=url)
            self.set_font("Main", "", 8.8)
            self.set_text_color(*TEXT)
            self.multi_cell(W - 4 - tw, 3.45, " " + note, new_x="LMARGIN", new_y="NEXT")
        else:
            self.multi_cell(W - 4, 3.45, f"{title} {note}", new_x="LMARGIN", new_y="NEXT")

    def kv(self, key, val):
        self.set_font("Main", "B", 8.8)
        self.set_text_color(*TEXT)
        self.cell(38, 3.6, key)
        self.set_font("Main", "", 8.8)
        self.multi_cell(W - 38, 3.6, val, new_x="LMARGIN", new_y="NEXT")


def build_en():
    p = CV()
    p.add_page()
    p.header_block(
        "OTHMANE B.",
        "Security Engineer - CSIRT L3 · Forensics · Malware Analysis · Detection Engineering",
    )
    p.links_line([
        ("Paris, France", None, False),
        ("othmaneb@proton.me", "mailto:othmaneb@proton.me", False),
        ("Portfolio: indestiny0xff.github.io", "https://indestiny0xff.github.io/", True),
        ("Blog: indestiny0xff.github.io/blog", "https://indestiny0xff.github.io/blog/", False),
    ])
    p.links_line([
        ("github.com/indestiny0xff", "https://github.com/indestiny0xff", False),
        ("github.com/indestiny0xff/HuntingBadGuys-PUBLIC", "https://github.com/indestiny0xff/HuntingBadGuys-PUBLIC", False),
        ("x.com/indestiny_cti", "https://x.com/indestiny_cti", False),
    ])
    p.ln(0.8)

    p.section("Summary")
    p.para(
        "Security Engineer - CSIRT L3 at BNP Paribas CIB, specialized in forensics, malware analysis, "
        "detection engineering and blue team operations, and creator of HuntingBadGuys, a threat "
        "infrastructure intelligence platform. Master's degree in Intelligence & Cyber Threats obtained in 2026, "
        "after an R&D engineering role at Gatewatcher and a CERT analyst role at OWN Security."
    )

    p.section("Experience")
    p.role("Security Engineer - CSIRT L3", "BNP Paribas CIB", "Paris, France | Sep 2026 - Present")
    p.ln(0.5)
    p.role("R&D Engineer", "Gatewatcher", "Cyber Campus, Puteaux, France | Sep 2025 - Aug 2026")
    p.bullet("Designed a Suricata ruleset enrichment engine powered by LLMs and threat intelligence, "
             "built on an applied LLM study and methodology; it adds context and verdict guidance to "
             "every NDR alert and reduces manual triage effort for SOC analysts.")
    p.bullet("Automated vulnerability monitoring reports on critical vulnerabilities, turning a "
             "multi-hour manual process into a repeatable pipeline delivered to clients.")
    p.bullet("Designed Suricata and YARA detection rules extending product coverage of current attacker "
             "tooling; produced threat actor intelligence reports feeding detection priorities and "
             "client briefings.")
    p.ln(0.5)
    p.role("CERT Analyst", "OWN Security", "Paris, France | Sep 2023 - Jul 2025")
    p.bullet("Drafted technical reports on APT and cybercrime campaigns, used directly by clients to "
             "adapt their defensive posture.")
    p.bullet("Ran strategic monitoring of ransomware and infostealer ecosystems and mapped cybercrime "
             "groups' infrastructure in support of long-term tracking and attribution.")
    p.bullet("Performed malware analysis covering infection chains, obfuscation and encryption methods, "
             "and turned the findings into actionable intelligence.")
    p.ln(0.5)
    p.role("Security Automation Intern", "ORHUS", "Jul 2023 - Aug 2023")
    p.bullet("Audited Google Workspace security processes (identities, access controls, configuration "
             "baselines), developed Python tooling automating configuration audits and monitoring "
             "workflows, and recommended security posture improvements.")

    p.section("Projects")
    p.proj("HuntingBadGuys.",
           "([github.com/indestiny0xff/HuntingBadGuys-PUBLIC](https://github.com/indestiny0xff/HuntingBadGuys-PUBLIC)) "
           "Threat infrastructure intelligence platform designed and built end-to-end: 16+ concurrent "
           "collection modules (DNS, WHOIS, HTTP chains, Certificate Transparency, BGP/ASN, GeoIP), a "
           "65-pattern IOC extraction engine, binary analysis (hex, disassembly, decompilation, DIE), an "
           "AST-based query language, pHash/MinHash clustering, automated feeds (OpenPhish, URLhaus, "
           "ThreatFox) and one-click STIX 2.1 reports.")
    p.proj("VulnDetection.",
           "([github.com/indestiny0xff/VulnDetection](https://github.com/indestiny0xff/VulnDetection)) "
           "LLM-assisted detection engineering where the output is tested instead of trusted: from a CVE, "
           "it generates Sigma, Suricata and Falco rules, hunting queries and a safe discovery check, then "
           "runs a PoC against the vulnerable product in a Docker lab and replays the rules on the capture.")
    p.proj("Pawlice.",
           "([github.com/indestiny0xff/pawlice](https://github.com/indestiny0xff/pawlice)) "
           "Behavioural threat detection for home computers, in Go for Windows, Linux and macOS: about 140 "
           "scored detections mapped to MITRE ATT&CK (fake CAPTCHA pastes, persistence, credential theft, "
           "ransomware), explained in plain words by a desktop cat. Single file, fully local.")
    p.proj("EZ Tools on Linux.",
           "([github.com/indestiny0xff/Eztoollinux](https://github.com/indestiny0xff/Eztoollinux)) "
           "Runs Eric Zimmerman's 17 Windows forensic tools natively on Linux (host or Docker), with an "
           "orchestrator that parses every artifact of a mounted drive into one SQLite database and a web UI.")
    p.proj("CLICKFIX Analytics Platform (SEKOIA).",
           "Automates ClickFix infection-chain analysis from a single URL: static and dynamic analysis, "
           "VM execution, malware identification, and LLM reasoning with MCP integrations.")
    p.proj("CLAAR (Oteria team project).",
           "Collaborative anti-disinformation platform introducing Indicators of Disinformation (IODs); "
           "designed and integrated the browser extension collecting from TikTok, Telegram and websites "
           "through their APIs.")
    p.proj("Telegram Intelligence Collection.",
           "Automated monitoring of cybercriminal Telegram channels via the Telegram API, extracting "
           "aliases, wallets and infrastructure indicators; delivered the school talk \"Telegram OSINT 101\".")

    p.section("Publications & Research")
    p.pub("Research blog: indestiny0xff.github.io/blog",
          "· reverse engineering, malware analysis and threat research write-ups.",
          "https://indestiny0xff.github.io/blog/")
    p.pub("Data breach: the operations of Charming Kitten revealed",
          "· Gatewatcher Lab article.",
          "https://www.gatewatcher.com/en/lab/data-breach-the-operations-of-charming-kitten-revealed/")
    p.pub("Telegram OSINT 101",
          "· talk at Oteria Cyber School: tracking a cybercriminal group through the Telegram API.")

    p.section("Skills")
    p.kv("Languages", "Python, C, PowerShell, Bash, x86/x64 assembly")
    p.kv("Reverse engineering", "Ghidra, IDA, x32dbg/x64dbg, Windows/Linux kernel internals")
    p.kv("Detection", "Suricata, YARA, Sigma, KQL")
    p.kv("CTI & OSINT", "MISP, OpenCTI, Intel 471, TRM Labs, Urlscan, VirusTotal, Censys, Shodan, API reverse engineering")
    p.kv("DFIR & SOC", "Volatility, Autopsy, EZ Tools, Wazuh, Elastic, log analysis")
    p.kv("Systems & tooling", "Linux, Docker, Git, virtualization")

    p.section("Education & Certifications")
    p.kv("Master's degree", "Intelligence & Cyber Threats, Reverse Engineering specialization, "
                            "Oteria Cyber School, 2024-2026 (degree obtained)")
    p.kv("Certifications", "Windows Malware Analysis for Hedgehogs (Beginner) and Malware Analysis: "
                           "Intermediate to Expert, by @struppigel; TOEIC 930/990")
    p.kv("Spoken languages", "Arabic (native), French (fluent), English (advanced, TOEIC 930)")

    p.output(os.path.join(OUT_DIR, "OthmaneB_CV_EN.pdf"))
    return p.pages_count


def build_fr():
    p = CV()
    p.add_page()
    p.header_block(
        "OTHMANE B.",
        "Security Engineer - CSIRT L3 · Forensic · Analyse de malwares · Detection Engineering",
    )
    p.links_line([
        ("Paris, France", None, False),
        ("othmaneb@proton.me", "mailto:othmaneb@proton.me", False),
        ("Portfolio: indestiny0xff.github.io", "https://indestiny0xff.github.io/", True),
        ("Blog : indestiny0xff.github.io/blog", "https://indestiny0xff.github.io/blog/", False),
    ])
    p.links_line([
        ("github.com/indestiny0xff", "https://github.com/indestiny0xff", False),
        ("github.com/indestiny0xff/HuntingBadGuys-PUBLIC", "https://github.com/indestiny0xff/HuntingBadGuys-PUBLIC", False),
        ("x.com/indestiny_cti", "https://x.com/indestiny_cti", False),
    ])
    p.ln(0.8)

    p.section("Profil")
    p.para(
        "Security Engineer - CSIRT L3 chez BNP Paribas CIB, spécialisé en forensic, analyse de "
        "malwares, detection engineering et blue team, créateur de HuntingBadGuys, une plateforme de "
        "threat infrastructure intelligence. Mastère Renseignement & Cybermenace obtenu en 2026, après des "
        "expériences chez Gatewatcher et OWN Security."
    )

    p.section("Expérience professionnelle")
    p.role("Security Engineer - CSIRT L3", "BNP Paribas CIB", "Paris, France | Sept 2026 - Aujourd'hui")
    p.ln(0.5)
    p.role("Ingénieur R&D", "Gatewatcher", "Cyber Campus, Puteaux, France | Sept 2025 - Août 2026")
    p.bullet("Conception d'un moteur d'enrichissement de rulesets Suricata reposant sur les LLM et la threat "
             "intelligence : contexte et aide au verdict sur chaque alerte NDR, moins de triage manuel.")
    p.bullet("Automatisation des rapports de veille sur les vulnérabilités critiques, transformant un "
             "processus manuel de plusieurs heures en pipeline reproductible livré aux clients.")
    p.bullet("Conception de règles Suricata et YARA étendant la couverture du produit ; rédaction de "
             "rapports sur les acteurs de la menace alimentant détection et briefings clients.")
    p.ln(0.5)
    p.role("Analyste CERT", "OWN Security", "Paris, France | Sept 2023 - Juil 2025")
    p.bullet("Rédaction de rapports techniques sur les campagnes APT et cybercriminelles, utilisés "
             "directement par les clients pour adapter leur posture défensive.")
    p.bullet("Veille stratégique sur les écosystèmes ransomware et infostealer et cartographie de "
             "l'infrastructure des groupes cybercriminels en soutien au tracking et à l'attribution.")
    p.bullet("Analyse technique de malwares : chaînes d'infection, obfuscation et méthodes de chiffrement, "
             "puis transformation des résultats en renseignement exploitable.")
    p.ln(0.5)
    p.role("Stagiaire en automatisation sécurité", "ORHUS", "Juil 2023 - Août 2023")
    p.bullet("Audit de sécurité d'un environnement Google Workspace (identités, accès, configurations), "
             "outils Python automatisant audits et supervision, recommandations de posture de sécurité.")

    p.section("Projets")
    p.proj("HuntingBadGuys.",
           "([github.com/indestiny0xff/HuntingBadGuys-PUBLIC](https://github.com/indestiny0xff/HuntingBadGuys-PUBLIC)) "
           "Plateforme de threat infrastructure intelligence conçue et développée de bout en bout : 16+ "
           "modules de collecte concurrents (DNS, WHOIS, chaînes HTTP, Certificate Transparency, BGP/ASN, "
           "GeoIP), moteur d'extraction d'IOC à 65 patterns, labo d'analyse binaire, langage de requête "
           "basé AST, clustering pHash/MinHash, feeds automatisés et rapports STIX 2.1 en un clic.")
    p.proj("VulnDetection.",
           "([github.com/indestiny0xff/VulnDetection](https://github.com/indestiny0xff/VulnDetection)) "
           "Detection engineering assisté par LLM, où la sortie est testée plutôt que crue sur parole : à "
           "partir d'une CVE, génération de règles Sigma, Suricata et Falco et de requêtes de hunting, puis "
           "exécution d'un PoC sur le produit vulnérable dans un lab Docker et rejeu des règles sur la capture.")
    p.proj("Pawlice.",
           "([github.com/indestiny0xff/pawlice](https://github.com/indestiny0xff/pawlice)) "
           "Détection comportementale des menaces pour ordinateurs personnels, en Go, pour Windows, Linux "
           "et macOS : environ 140 détections notées et rattachées à MITRE ATT&CK (faux CAPTCHA, persistance, "
           "vol d'identifiants, ransomware), expliquées simplement par un chat de bureau. Fichier unique, local.")
    p.proj("EZ Tools on Linux.",
           "([github.com/indestiny0xff/Eztoollinux](https://github.com/indestiny0xff/Eztoollinux)) "
           "Les 17 outils forensiques Windows d'Eric Zimmerman nativement sous Linux, avec un orchestrateur "
           "parsant chaque artefact d'un disque monté vers une base SQLite et une interface web.")
    p.proj("CLICKFIX Analytics Platform (SEKOIA).",
           "Automatise l'analyse des chaînes d'infection ClickFix à partir d'une URL : analyses statique "
           "et dynamique, exécution en VM, identification du malware, raisonnement LLM avec intégrations MCP.")
    p.proj("CLAAR (projet d'équipe, Oteria).",
           "Plateforme collaborative anti-désinformation introduisant les Indicators of Disinformation "
           "(IODs), avec une extension navigateur collectant TikTok, Telegram et sites web via leurs APIs.")
    p.proj("Collecte d'intelligence sur Telegram.",
           "Surveillance automatisée de canaux cybercriminels via l'API Telegram, avec extraction d'alias, "
           "de wallets et d'indicateurs d'infrastructure.")

    p.section("Publications & Recherche")
    p.pub("Blog de recherche : indestiny0xff.github.io/blog",
          "· write-ups de reverse engineering, d'analyse de malwares et de threat research.",
          "https://indestiny0xff.github.io/blog/")
    p.pub("Data breach: the operations of Charming Kitten revealed",
          "· article Gatewatcher Lab.",
          "https://www.gatewatcher.com/en/lab/data-breach-the-operations-of-charming-kitten-revealed/")
    p.pub("Telegram OSINT 101",
          "· présentation à Oteria Cyber School : tracking d'un groupe cybercriminel via l'API Telegram.")

    p.section("Compétences")
    p.kv("Langages", "Python, C, PowerShell, Bash, assembleur x86/x64")
    p.kv("Reverse engineering", "Ghidra, IDA, x32dbg/x64dbg, internals kernel Windows/Linux")
    p.kv("Détection", "Suricata, YARA, Sigma, KQL")
    p.kv("CTI & OSINT", "MISP, OpenCTI, Intel 471, TRM Labs, Urlscan, VirusTotal, Censys, Shodan, reverse d'API")
    p.kv("DFIR & SOC", "Volatility, Autopsy, EZ Tools, Wazuh, Elastic, analyse de logs")
    p.kv("Systèmes & outils", "Linux, Docker, Git, virtualisation")

    p.section("Formation & Certifications")
    p.kv("Mastère", "Renseignement & Cybermenace, spécialisation Reverse Engineering, "
                    "Oteria Cyber School, 2024-2026 (diplôme obtenu)")
    p.kv("Certifications", "Windows Malware Analysis for Hedgehogs (Beginner) et Malware Analysis: "
                           "Intermediate to Expert, par @struppigel ; TOEIC 930/990")
    p.kv("Langues", "Arabe (natif), Français (courant), Anglais (avancé, TOEIC 930)")

    p.output(os.path.join(OUT_DIR, "OthmaneB_CV_FR.pdf"))
    return p.pages_count


os.makedirs(OUT_DIR, exist_ok=True)
print("EN pages:", build_en())
print("FR pages:", build_fr())
print("done")
