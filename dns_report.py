#!/usr/bin/env python3
"""
DNS Report Tool
Generates human-readable DNS and email configuration reports for domains.
Designed for Italian SMEs and agencies managing DNS configurations.
"""

import argparse
import sys
import dns.resolver
import dns.exception
from typing import List, Dict, Optional

LANG_LABELS = {
    'en': 'English',
    'it': 'Italiano'
}


def resolve_languages(option: str) -> List[str]:
    """Return a list of active languages based on CLI option."""
    if option == 'both':
        return ['en', 'it']
    return [option]


def print_section(title: str):
    """Print a formatted section header."""
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print(f"{'=' * 60}\n")


def print_subsection(title: str):
    """Print a formatted subsection header."""
    print(f"\n{'-' * 60}")
    print(f"  {title}")
    print(f"{'-' * 60}\n")


def localized_block(en_lines: List[str], it_lines: List[str], languages: List[str]):
    """Print a block of localized text."""
    text_map = {
        'en': en_lines,
        'it': it_lines
    }
    for idx, lang in enumerate(languages):
        print(f"[{LANG_LABELS[lang]}]")
        for line in text_map[lang]:
            print(line)
        if idx < len(languages) - 1:
            print()


def localized_line(en_text: str, it_text: str, languages: List[str]):
    """Print a single localized line."""
    localized_block([en_text], [it_text], languages)


def get_a_records(domain: str) -> List[str]:
    """Fetch A records (IPv4 addresses) for the domain."""
    try:
        answers = dns.resolver.resolve(domain, 'A')
        return [str(rdata) for rdata in answers]
    except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN, dns.exception.DNSException):
        return []


def get_aaaa_records(domain: str) -> List[str]:
    """Fetch AAAA records (IPv6 addresses) for the domain."""
    try:
        answers = dns.resolver.resolve(domain, 'AAAA')
        return [str(rdata) for rdata in answers]
    except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN, dns.exception.DNSException):
        return []


def get_cname_records(domain: str) -> List[str]:
    """Fetch CNAME records (canonical names) for the domain."""
    try:
        answers = dns.resolver.resolve(domain, 'CNAME')
        return [str(rdata.target) for rdata in answers]
    except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN, dns.exception.DNSException):
        return []


def get_mx_records(domain: str) -> List[Dict[str, any]]:
    """Fetch MX records (mail exchangers) for the domain, sorted by priority."""
    try:
        answers = dns.resolver.resolve(domain, 'MX')
        mx_list = [{'priority': rdata.preference, 'host': str(rdata.exchange)} for rdata in answers]
        return sorted(mx_list, key=lambda x: x['priority'])
    except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN, dns.exception.DNSException):
        return []


def get_txt_records(domain: str) -> List[str]:
    """Fetch all TXT records for the domain."""
    try:
        answers = dns.resolver.resolve(domain, 'TXT')
        # TXT records can be split across multiple strings, join them
        return [''.join([s.decode('utf-8') if isinstance(s, bytes) else s for s in rdata.strings]) 
                for rdata in answers]
    except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN, dns.exception.DNSException):
        return []


def extract_email_records(txt_records: List[str]) -> Dict[str, Optional[str]]:
    """Extract SPF, DKIM, and DMARC records from TXT records."""
    email_records = {
        'SPF': None,
        'DKIM': None,
        'DMARC': None
    }
    
    for record in txt_records:
        record_upper = record.upper()
        if record.startswith('v=spf1') or 'SPF' in record_upper:
            email_records['SPF'] = record
        elif record.startswith('v=DKIM1') or 'DKIM' in record_upper:
            email_records['DKIM'] = record
        elif record.startswith('v=DMARC1') or 'DMARC' in record_upper:
            email_records['DMARC'] = record
    
    return email_records


def print_a_records(domain: str, languages: List[str]):
    """Print A records with explanation."""
    print_subsection("A Records (IPv4 Addresses)")
    localized_block(
        [
            "These point your domain to an IPv4 address (like a street address for your website).",
            "Most websites need at least one A record.\n"
        ],
        [
            "Collegano il dominio a un indirizzo IPv4 (come l'indirizzo di casa del sito).",
            "Quasi tutti i siti hanno almeno un record A.\n"
        ],
        languages
    )
    
    records = get_a_records(domain)
    if records:
        for record in records:
            print(f"  • {record}")
    else:
        localized_line(
            "  ⚠️  No A records found",
            "  ⚠️  Nessun record A trovato",
            languages
        )


def print_aaaa_records(domain: str, languages: List[str]):
    """Print AAAA records with explanation."""
    print_subsection("AAAA Records (IPv6 Addresses)")
    localized_block(
        [
            "These point your domain to an IPv6 address (newer internet protocol).",
            "Optional but recommended for modern websites.\n"
        ],
        [
            "Indicano un indirizzo IPv6 (il protocollo più recente).",
            "Non obbligatori ma consigliati per siti moderni.\n"
        ],
        languages
    )
    
    records = get_aaaa_records(domain)
    if records:
        for record in records:
            print(f"  • {record}")
    else:
        localized_line(
            "  ℹ️  No AAAA records found (this is usually fine)",
            "  ℹ️  Nessun record AAAA trovato (di solito va bene)",
            languages
        )


def print_cname_records(domain: str, languages: List[str]):
    """Print CNAME records with explanation."""
    print_subsection("CNAME Records (Aliases)")
    localized_block(
        [
            "These create an alias pointing to another domain name.",
            "Common for subdomains like www or mail.\n"
        ],
        [
            "Creano un alias che punta a un altro dominio.",
            "Usati spesso per sottodomini come www o mail.\n"
        ],
        languages
    )
    
    records = get_cname_records(domain)
    if records:
        for record in records:
            print(f"  • {domain} → {record}")
    else:
        localized_line(
            "  ℹ️  No CNAME records found",
            "  ℹ️  Nessun record CNAME trovato",
            languages
        )


def print_mx_records(domain: str, languages: List[str]):
    """Print MX records with explanation."""
    print_subsection("MX Records (Mail Servers)")
    localized_block(
        [
            "These tell email servers where to deliver emails for your domain.",
            "Lower priority numbers = higher priority (mail tries servers in order).\n"
        ],
        [
            "Dicono ai server di posta dove consegnare le email del dominio.",
            "Più bassa è la priorità, più il server viene provato per primo.\n"
        ],
        languages
    )
    
    records = get_mx_records(domain)
    if records:
        for record in records:
            print(f"  • Priority {record['priority']}: {record['host']}")
    else:
        localized_line(
            "  ⚠️  No MX records found - email will not work for this domain!",
            "  ⚠️  Nessun record MX: le email non funzioneranno su questo dominio!",
            languages
        )


def print_txt_records(domain: str, languages: List[str]):
    """Print all TXT records with focus on email-related ones."""
    print_subsection("TXT Records (Text Records)")
    localized_block(
        [
            "These contain text information, often used for email security and verification.\n"
        ],
        [
            "Contengono informazioni testuali, spesso per sicurezza e verifiche email.\n"
        ],
        languages
    )
    
    all_txt = get_txt_records(domain)
    email_records = extract_email_records(all_txt)
    
    # Print email-specific records first
    if email_records['SPF']:
        localized_line(
            "  📧 SPF Record (Email Sender Verification):",
            "  📧 Record SPF (verifica server mittenti):",
            languages
        )
        print(f"     {email_records['SPF']}\n")
    else:
        localized_line(
            "  ⚠️  No SPF record found - email deliverability may be affected\n",
            "  ⚠️  Nessun record SPF: la consegna delle email può soffrire\n",
            languages
        )
    
    if email_records['DMARC']:
        localized_line(
            "  📧 DMARC Record (Email Authentication Policy):",
            "  📧 Record DMARC (politica di autenticazione email):",
            languages
        )
        print(f"     {email_records['DMARC']}\n")
    else:
        localized_line(
            "  ⚠️  No DMARC record found - recommended for email security\n",
            "  ⚠️  Nessun record DMARC: consigliato per la sicurezza email\n",
            languages
        )
    
    if email_records['DKIM']:
        localized_line(
            "  📧 DKIM Record (Email Signature):",
            "  📧 Record DKIM (firma delle email):",
            languages
        )
        print(f"     {email_records['DKIM']}\n")
    else:
        localized_line(
            "  ℹ️  No DKIM record found (often configured at mail provider level)\n",
            "  ℹ️  Nessun record DKIM (spesso gestito dal provider email)\n",
            languages
        )
    
    # Print other TXT records
    other_txt = [r for r in all_txt if not any(
        r.startswith(prefix) for prefix in ['v=spf1', 'v=DKIM1', 'v=DMARC1']
    )]
    
    if other_txt:
        localized_line(
            "  📝 Other TXT Records:",
            "  📝 Altri record TXT:",
            languages
        )
        for record in other_txt:
            print(f"     {record}\n")
    elif not all_txt:
        localized_line(
            "  ℹ️  No TXT records found",
            "  ℹ️  Nessun record TXT trovato",
            languages
        )


def generate_report(domain: str, languages: List[str]):
    """Generate the complete DNS report for a domain."""
    print_section(f"DNS Report for: {domain}")
    localized_block(
        [
            "Generated report showing DNS configuration and email setup.\n"
        ],
        [
            "Report generato con DNS e configurazioni email.\n"
        ],
        languages
    )
    
    print_a_records(domain, languages)
    print_aaaa_records(domain, languages)
    print_cname_records(domain, languages)
    print_mx_records(domain, languages)
    print_txt_records(domain, languages)
    
    print_section("Report Complete")
    localized_block(
        [
            "For examples of good configurations and common mistakes,",
            "see: examples/README-examples.md\n"
        ],
        [
            "Per esempi di buone configurazioni ed errori comuni,",
            "vai su: examples/README-examples.md\n"
        ],
        languages
    )


def main():
    """Main entry point for the script."""
    parser = argparse.ArgumentParser(
        description="Generate a human-readable DNS/email report for Italian SMEs.",
    )
    parser.add_argument(
        "domain",
        help="Domain to inspect (example.com or www.example.com)",
    )
    parser.add_argument(
        "--lang",
        choices=['en', 'it', 'both'],
        default='both',
        help="Language of the explanations (default: both English and Italian)",
    )
    args = parser.parse_args()
    
    domain = args.domain.strip().lower()
    
    # Remove protocol if present
    if domain.startswith('http://') or domain.startswith('https://'):
        domain = domain.split('//')[1]
    
    # Remove trailing slash
    domain = domain.rstrip('/')
    
    languages = resolve_languages(args.lang)
    
    try:
        generate_report(domain, languages)
    except KeyboardInterrupt:
        print("\n\nReport generation cancelled.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error generating report: {e}")
        print("Please check that the domain name is correct and you have internet connectivity.")
        sys.exit(1)


if __name__ == "__main__":
    main()

