# DNS Configuration Examples

This document provides examples of good DNS configurations and common mistakes to avoid. These examples are designed to help Italian SMEs and agencies understand proper DNS setup.

---

## Example 1: Good Setup - Domain with External Hosting and Google Workspace Email

### Scenario
- Domain registered at a generic registrar (e.g., Aruba, Register.it)
- Website hosted on a separate hosting provider (e.g., Vercel, Netlify, or a VPS)
- Email managed by Google Workspace

### DNS Records Configuration

```
A Records:
  example.com → 192.0.2.1 (your hosting provider's IP)

CNAME Records:
  www.example.com → example.com (or directly to hosting provider)

MX Records (sorted by priority):
  Priority 1: aspmx.l.google.com
  Priority 5: alt1.aspmx.l.google.com
  Priority 5: alt2.aspmx.l.google.com
  Priority 10: alt3.aspmx.l.google.com
  Priority 10: alt4.aspmx.l.google.com

TXT Records:
  SPF: v=spf1 include:_spf.google.com ~all
  DMARC: v=DMARC1; p=quarantine; rua=mailto:dmarc@example.com
```

### Explanation
- **A Record**: Points your main domain to your website's server
- **CNAME for www**: Redirects www to your main domain (or hosting)
- **MX Records**: Google's mail servers handle your email
- **SPF Record**: Authorizes Google to send email on your behalf
- **DMARC Record**: Sets policy for handling emails that fail authentication

---

## Example 2: Good Setup - Domain with Cloudflare and Email Provider

### Scenario
- Domain using Cloudflare for DNS and CDN
- Website on Cloudflare Pages or external hosting
- Email with a provider like Microsoft 365 or Zoho

### DNS Records Configuration

```
A Records:
  example.com → 192.0.2.1 (or use Cloudflare proxy - orange cloud)

CNAME Records:
  www.example.com → example.com

MX Records:
  Priority 10: mail.example.com (or provider's mail server)

TXT Records:
  SPF: v=spf1 include:spf.protection.outlook.com ~all
  DMARC: v=DMARC1; p=none; rua=mailto:admin@example.com
```

---

## SPF Record Templates

SPF (Sender Policy Framework) records tell email servers which servers are allowed to send email for your domain.

### Basic SPF Templates

**Google Workspace:**
```
v=spf1 include:_spf.google.com ~all
```

**Microsoft 365:**
```
v=spf1 include:spf.protection.outlook.com ~all
```

**Multiple Providers (Google + Custom Server):**
```
v=spf1 include:_spf.google.com ip4:192.0.2.1 ~all
```

**Zoho Mail:**
```
v=spf1 include:zoho.eu ~all
```

**Aruba Email:**
```
v=spf1 include:spf.aruba.it ~all
```

### SPF Record Components Explained

- `v=spf1` - SPF version 1
- `include:domain.com` - Include another domain's SPF rules
- `ip4:192.0.2.1` - Allow specific IPv4 address
- `ip6:2001:db8::1` - Allow specific IPv6 address
- `~all` - Soft fail (mark as suspicious but don't reject)
- `-all` - Hard fail (reject emails from unauthorized servers)
- `?all` - Neutral (no policy)

---

## Common DNS Mistakes and How to Fix Them

### 1. ❌ Duplicate SPF Records

**Problem:** Multiple TXT records starting with `v=spf1`

**Why it's bad:** Email servers can only use one SPF record. Multiple records cause confusion and may break email delivery.

**Fix:** Combine all SPF rules into a single TXT record:
```
v=spf1 include:_spf.google.com ip4:192.0.2.1 ~all
```

---

### 2. ❌ Missing MX Records

**Problem:** No MX records configured for the domain

**Why it's bad:** Email cannot be delivered to your domain. Servers don't know where to send emails.

**Fix:** Add MX records pointing to your email provider's mail servers.

---

### 3. ❌ Wrong CNAME Records

**Problem:** CNAME pointing to a non-existent domain or conflicting with other records

**Why it's bad:** CNAME records cannot coexist with A, MX, or TXT records for the same domain. Also, if the target doesn't exist, the domain won't resolve.

**Fix:** 
- Ensure the target domain exists and resolves correctly
- Don't use CNAME on the root domain if you have other records
- Use A records instead when possible

---

### 4. ❌ Incorrect MX Priority

**Problem:** MX records with wrong priority order (higher numbers = lower priority)

**Why it's bad:** Email servers try MX records in order of priority. Wrong order can cause delays or failures.

**Fix:** Set your primary mail server to priority 10, backup servers to 20, 30, etc.

---

### 5. ❌ Missing or Incorrect SPF Record

**Problem:** No SPF record, or SPF doesn't include your email provider

**Why it's bad:** Emails may be marked as spam or rejected by receiving servers.

**Fix:** Add a proper SPF record that includes your email provider:
```
v=spf1 include:_spf.google.com ~all
```

---

### 6. ❌ Missing DMARC Record

**Problem:** No DMARC policy configured

**Why it's bad:** No protection against email spoofing. Your domain can be used to send fake emails.

**Fix:** Add a DMARC record (start with `p=none` to monitor, then move to `p=quarantine` or `p=reject`):
```
v=DMARC1; p=none; rua=mailto:dmarc@example.com
```

---

### 7. ❌ A Record Pointing to Wrong IP

**Problem:** A record points to an old server or wrong IP address

**Why it's bad:** Website won't load, or loads the wrong site.

**Fix:** Update the A record to point to the correct server IP address.

---

### 8. ❌ Conflicting www and non-www Setup

**Problem:** Both www and non-www point to different places, or one doesn't work

**Why it's bad:** Users may get errors or see different content depending on which version they use.

**Fix:** 
- Set up CNAME: `www.example.com → example.com`
- Or set both to point to the same IP/server
- Configure redirects at the web server level

---

## Quick Checklist for Good DNS Setup

- [ ] At least one A record pointing to your website server
- [ ] CNAME for www subdomain (or A record)
- [ ] MX records configured for email delivery
- [ ] Single SPF record that includes your email provider
- [ ] DMARC record configured (start with `p=none` for monitoring)
- [ ] All records point to existing, working servers
- [ ] No duplicate or conflicting records
- [ ] DNS changes have propagated (can take up to 48 hours)

---

## Testing Your DNS Configuration

After making DNS changes:

1. **Wait for propagation** (usually 15 minutes to 48 hours)
2. **Use the DNS report tool:**
   ```bash
   python dns_report.py yourdomain.com
   ```
3. **Test email delivery** by sending a test email to your domain
4. **Check SPF/DMARC** using online tools like:
   - mxtoolbox.com
   - dmarcian.com/dmarc-inspector

---

## Need Help?

If you're unsure about your DNS configuration, consult with your hosting provider, email provider, or a technical agency like Ctrl Studio.

