# DNS Report Tool

A simple Python CLI tool that generates human-readable DNS and email configuration reports for any domain. Designed for Italian SMEs and agencies that manage DNS configurations for clients.

## What It Does

This tool inspects a domain's DNS records and displays:
- **A Records** - IPv4 addresses (where your website points)
- **AAAA Records** - IPv6 addresses (optional, modern protocol)
- **CNAME Records** - Domain aliases (like www subdomains)
- **MX Records** - Mail servers (where emails are delivered)
- **TXT Records** - Text records, with special focus on:
  - **SPF** - Email sender verification
  - **DKIM** - Email signatures
  - **DMARC** - Email authentication policy

Each section includes brief explanations in simple English to help non-technical users understand their DNS configuration.

## Who Is This For?

- **Small and medium businesses** in Italy who want to understand their DNS setup
- **Agencies** (like Ctrl Studio) that manage DNS for multiple clients
- **Web developers** who need to quickly check DNS configurations
- **Anyone** who wants a clear, readable DNS report without technical jargon

## Installation

### Prerequisites

- Python 3.6 or higher
- Internet connection

### Install Dependencies

1. Clone or download this repository
2. Install required Python packages:

```bash
pip install -r requirements.txt
```

Or install directly:

```bash
pip install dnspython
```

## Usage

Run the script with a domain name as an argument:

```bash
python dns_report.py example.com
```

By default the explanations are printed in **both English and Italian**.  
Use `--lang en` or `--lang it` if you only want one language:

```bash
python dns_report.py example.com --lang en
python dns_report.py esempio.it --lang it
```

## Sample Output

Here's what a report looks like for a typical domain (shortened):

```
============================================================
  DNS Report for: example.com
============================================================

[English]
Generated report showing DNS configuration and email setup.

[Italiano]
Report generato con DNS e configurazioni email.

------------------------------------------------------------
  A Records (IPv4 Addresses)
------------------------------------------------------------

[English]
These point your domain to an IPv4 address (like a street address for your website).
Most websites need at least one A record.

[Italiano]
Collegano il dominio a un indirizzo IPv4 (come l'indirizzo di casa del sito).
Quasi tutti i siti hanno almeno un record A.

  • 192.0.2.1

------------------------------------------------------------
  AAAA Records (IPv6 Addresses)
------------------------------------------------------------

These point your domain to an IPv6 address (newer internet protocol).
Optional but recommended for modern websites.

  ℹ️  No AAAA records found (this is usually fine)

------------------------------------------------------------
  CNAME Records (Aliases)
------------------------------------------------------------

These create an alias pointing to another domain name.
Common for subdomains like www or mail.

  • example.com → example.com

------------------------------------------------------------
  MX Records (Mail Servers)
------------------------------------------------------------

These tell email servers where to deliver emails for your domain.
Lower priority numbers = higher priority (mail tries servers in order).

  • Priority 1: aspmx.l.google.com
  • Priority 5: alt1.aspmx.l.google.com
  • Priority 5: alt2.aspmx.l.google.com

------------------------------------------------------------
  TXT Records (Text Records)
------------------------------------------------------------

[English]
These contain text information, often used for email security and verification.

[Italiano]
Contengono informazioni testuali, spesso per sicurezza e verifiche email.

  📧 SPF Record (Email Sender Verification):
     v=spf1 include:_spf.google.com ~all

  📧 DMARC Record (Email Authentication Policy):
     v=DMARC1; p=quarantine; rua=mailto:dmarc@example.com

  ℹ️  No DKIM record found (often configured at mail provider level)

============================================================
  Report Complete
============================================================

[English]
For examples of good configurations and common mistakes,
see: examples/README-examples.md

[Italiano]
Per esempi di buone configurazioni ed errori comuni,
vai su: examples/README-examples.md
```

## Example Output for a Domain with Issues

```
============================================================
  DNS Report for: problem-domain.com
============================================================

------------------------------------------------------------
  A Records (IPv4 Addresses)
------------------------------------------------------------

These point your domain to an IPv4 address (like a street address for your website).
Most websites need at least one A record.

  • 192.0.2.1

------------------------------------------------------------
  MX Records (Mail Servers)
------------------------------------------------------------

These tell email servers where to deliver emails for your domain.
Lower priority numbers = higher priority (mail tries servers in order).

  ⚠️  No MX records found - email will not work for this domain!

------------------------------------------------------------
  TXT Records (Text Records)
------------------------------------------------------------

These contain text information, often used for email security and verification.

  ⚠️  No SPF record found - email deliverability may be affected

  ⚠️  No DMARC record found - recommended for email security
```

## Understanding the Report

### A Records
These are the most basic DNS records. They point your domain name to an IP address where your website is hosted. Every website needs at least one A record.

### AAAA Records
Similar to A records but for IPv6 (the newer internet protocol). Not required but recommended for modern websites.

### CNAME Records
Create aliases. For example, `www.example.com` can point to `example.com`. Useful for subdomains.

### MX Records
Essential for email. These tell email servers where to deliver emails sent to your domain. Without MX records, email won't work.

### TXT Records
Text records used for various purposes, especially email security:
- **SPF**: Prevents email spoofing by listing authorized sending servers
- **DMARC**: Policy for handling emails that fail authentication
- **DKIM**: Cryptographic signatures for email (often configured at provider level)

## Common Issues and Next Steps

If the report shows warnings (⚠️), check the `examples/README-examples.md` file for:
- Examples of good DNS configurations
- Common mistakes and how to fix them
- SPF record templates for popular email providers
- Step-by-step guidance

## Troubleshooting

**"No module named 'dns'"**
- Install dependencies: `pip install -r requirements.txt`

**"No records found"**
- Check that the domain name is spelled correctly
- DNS changes can take up to 48 hours to propagate
- Some domains may not have all record types configured

**"Connection timeout" or network errors**
- Check your internet connection
- Some DNS servers may be temporarily unavailable
- Try again in a few minutes

## Files in This Repository

- `dns_report.py` - Main script
- `requirements.txt` - Python dependencies
- `examples/README-examples.md` - Configuration examples and common mistakes
- `README.md` - This file

## License

This tool is provided as-is for use by Ctrl Studio and clients. Feel free to modify and use as needed.

## Support

For questions or issues:
- Check `examples/README-examples.md` for configuration guidance
- Consult with your hosting or email provider
- Contact Ctrl Studio for professional DNS management services

---

**Made for Italian SMEs and agencies managing DNS configurations.**

