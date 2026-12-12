# PDF Generator for SK E-Seal Research Summary
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors

doc = SimpleDocTemplate('G:/My Drive/SK_RE/SK_ESeal_Research_Summary.pdf', pagesize=A4,
                        topMargin=1*cm, bottomMargin=1*cm, leftMargin=1.5*cm, rightMargin=1.5*cm)

styles = getSampleStyleSheet()
title_style = ParagraphStyle('Title', parent=styles['Title'], fontSize=18, spaceAfter=20, textColor=colors.HexColor('#1a5276'))
h1_style = ParagraphStyle('H1', parent=styles['Heading1'], fontSize=14, spaceAfter=10, spaceBefore=15, textColor=colors.HexColor('#2874a6'))
h2_style = ParagraphStyle('H2', parent=styles['Heading2'], fontSize=12, spaceAfter=8, spaceBefore=12, textColor=colors.HexColor('#2e86ab'))
body_style = ParagraphStyle('Body', parent=styles['Normal'], fontSize=9, spaceAfter=6, leading=12)
small_style = ParagraphStyle('Small', parent=styles['Normal'], fontSize=8, spaceAfter=4, leading=10)

story = []

# Title
story.append(Paragraph('Comprehensive Research Summary: SK ID Solutions Remote E-Seal Service', title_style))
story.append(Paragraph('Consolidated Analysis from SK_RE Research Documents | December 2025', body_style))
story.append(Spacer(1, 0.3*inch))

# Overview
story.append(Paragraph('1. Overview', h1_style))
story.append(Paragraph('This research collection examines the <b>Qualified Remote Electronic Seal (E-Seal) market opportunity</b> for SK ID Solutions, covering regulatory frameworks, technical requirements, competitive landscape, and market validation across the Baltic and EU regions.', body_style))

# Core Problem
story.append(Paragraph('2. The Core Problem and Solution', h1_style))
story.append(Paragraph('<b>The Problem (3 Key Barriers)</b>', h2_style))

problem_data = [
    ['Barrier', 'Description'],
    ['Build Trap', 'On-premise HSMs cost >30,000 EUR upfront, require ISO/eIDAS audits'],
    ['Manual Bottleneck', 'USB-token solutions require human PIN entry, impossible for M2M'],
    ['Aggregator Friction', 'Existing SaaS providers focus on Advanced seals, leaving compliance gaps']
]
t = Table(problem_data, colWidths=[1.5*inch, 4.5*inch])
t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2874a6')),
                       ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                       ('FONTSIZE', (0, 0), (-1, -1), 8),
                       ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                       ('VALIGN', (0, 0), (-1, -1), 'TOP')]))
story.append(t)
story.append(Spacer(1, 0.15*inch))

story.append(Paragraph('<b>The Proposed Solution: Sealing as a Service</b>', h2_style))
story.append(Paragraph('- <b>Zero infrastructure</b> - Clients get Qualified Seals without buying/hosting HSMs (Opex vs CapEx)', small_style))
story.append(Paragraph('- <b>M2M automation</b> - API-driven, millions of documents sealed without human intervention', small_style))
story.append(Paragraph('- <b>Highest legal assurance</b> - QES level non-repudiation with keys in SK certified QSCD/HSM', small_style))
story.append(Paragraph('- <b>One-stop-shop</b> - Certificate + hosting + remote sealing + timestamping combined', small_style))

# Regulatory Drivers
story.append(Paragraph('3. Regulatory Drivers and Use Cases', h1_style))

reg_data = [
    ['Regulation', 'Documents Affected', 'Sectors'],
    ['PSD2/PSD3, DORA', 'API calls, transactions, audit logs', 'Financial Services'],
    ['E-Invoicing / ViDA', 'Invoices, credit notes', 'B2G, B2B, Trade'],
    ['eIDAS 2.0', 'Long-term archived records', 'All sectors'],
    ['EHDS', 'Health records, clinical trials', 'Healthcare, Pharma'],
    ['eFTI Regulation', 'e-CMR freight documents', 'Logistics (2027+)'],
    ['EPREL', 'Product registrations', 'Energy/Manufacturing']
]
t = Table(reg_data, colWidths=[1.5*inch, 2.5*inch, 2*inch])
t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2874a6')),
                       ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                       ('FONTSIZE', (0, 0), (-1, -1), 8),
                       ('GRID', (0, 0), (-1, -1), 0.5, colors.grey)]))
story.append(t)
story.append(Spacer(1, 0.15*inch))

story.append(Paragraph('<b>Key Finding:</b> Only PSD2 API communication (Article 34 RTS) <b>mandates</b> Qualified seals. Banking documents, healthcare (currently), and most other use cases operate with Advanced seals.', body_style))

# Certificate Types
story.append(Paragraph('4. Certificate Types: QES vs AdES', h1_style))

cert_data = [
    ['Type', 'Legal Value', 'Technical Requirement'],
    ['Advanced (AdES)', 'High assurance, standard compliance', 'NCP-I standards, no QSCD required'],
    ['Qualified (QES)', 'HIGHEST legal value, proof of origin', 'Requires certified QSCD for key protection']
]
t = Table(cert_data, colWidths=[1.3*inch, 2.3*inch, 2.4*inch])
t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2874a6')),
                       ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                       ('FONTSIZE', (0, 0), (-1, -1), 8),
                       ('GRID', (0, 0), (-1, -1), 0.5, colors.grey)]))
story.append(t)
story.append(Paragraph('<b>Portfolio Analysis:</b> Only 5.4% of SK current certificates use QSCD. 94.6% use Advanced - most use cases do not legally require Qualified.', body_style))

# Baltic Market
story.append(Paragraph('5. Baltic Market Analysis', h1_style))

baltic_data = [
    ['Capability', 'LVRTC (Latvia)', 'Centre of Registers (LT)', 'SK Target'],
    ['Remote Qualified E-Seal', 'Partial (human auth)', 'Yes (mobile only)', 'YES - fully remote'],
    ['M2M Automation', 'NO', 'NO', 'YES - primary use'],
    ['Batch/Mass Sealing', 'API batches', 'NO', 'YES - unlimited'],
    ['Human-Free Operation', 'NO', 'NO', 'YES - API key auth']
]
t = Table(baltic_data, colWidths=[1.5*inch, 1.4*inch, 1.6*inch, 1.5*inch])
t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2874a6')),
                       ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                       ('FONTSIZE', (0, 0), (-1, -1), 7),
                       ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                       ('BACKGROUND', (3, 1), (3, -1), colors.HexColor('#d5f5e3'))]))
story.append(t)
story.append(Paragraph('<b>Critical Gap Validated:</b> Neither Latvia nor Lithuania offers true M2M qualified remote e-seal. Both require human authentication.', body_style))

story.append(PageBreak())

# Competitive Landscape
story.append(Paragraph('6. Competitive Landscape and Pricing', h1_style))

comp_data = [
    ['Provider', 'Model', 'Per-Seal Cost', 'Notes'],
    ['Dokobit', 'Hybrid SaaS', 'EUR 0.13-0.25', 'Market leader in portal space'],
    ['OpenApi', 'Pay-as-you-go', 'EUR 0.013-0.05', 'Lowest rate for high volume'],
    ['TrustLynx', 'Subscription', 'EUR 0.08-0.13', 'AdES level only (no QSCD)'],
    ['D-Trust', 'API/Remote', 'N/A (inquiry)', 'German market leader'],
    ['GlobalSign', 'Enterprise', 'Volume-based', 'Pan-European reach']
]
t = Table(comp_data, colWidths=[1.2*inch, 1.3*inch, 1.2*inch, 2.3*inch])
t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2874a6')),
                       ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                       ('FONTSIZE', (0, 0), (-1, -1), 8),
                       ('GRID', (0, 0), (-1, -1), 0.5, colors.grey)]))
story.append(t)
story.append(Spacer(1, 0.1*inch))

story.append(Paragraph('<b>Build vs Buy Threshold:</b> At >1M seals/year, internal HSM (~EUR 0.00055/seal) beats SaaS. Below 1M seals/year, SaaS is more economical.', body_style))

# Customer Volume
story.append(Paragraph('7. Customer Volume Potential', h1_style))

vol_data = [
    ['Customer', 'Monthly Volume (Est.)', 'Annual Value (@ EUR 0.015)'],
    ['Swedbank', '6-8M', 'EUR 1.08M - 1.44M'],
    ['SEB Bank', '~1.3M', 'EUR 234k'],
    ['Finnish PRH', '408k', 'EUR 73k'],
    ['Citadele', '~25k', 'EUR 4.5k']
]
t = Table(vol_data, colWidths=[1.5*inch, 2*inch, 2*inch])
t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2874a6')),
                       ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                       ('FONTSIZE', (0, 0), (-1, -1), 8),
                       ('GRID', (0, 0), (-1, -1), 0.5, colors.grey)]))
story.append(t)

# SWOT
story.append(Paragraph('8. SK ID SWOT Analysis', h1_style))

story.append(Paragraph('<b>Strengths:</b> Existing QTSP status on EU Trusted List | Strategic shareholder access (Swedbank, SEB, Telia) | Proven high-availability infrastructure | Integrated Qualified Timestamping | Baltic data sovereignty', small_style))
story.append(Paragraph('<b>Weaknesses:</b> Channel conflict with Dokobit/TrustLynx | Lacks SaaS sales motion | Missing developer portal/API gateway | Limited brand beyond Baltics', small_style))
story.append(Paragraph('<b>Opportunities:</b> ViDA and eFTI mandates create automatic market | M2M vacuum - high demand for headless automation | ERP ecosystem partnerships | Healthcare vertical (EHDS 2029+)', small_style))
story.append(Paragraph('<b>Threats:</b> Aggregators commoditizing QTSPs | Pan-European giants entering Baltic market | Risk of market downgrading to Advanced seals', small_style))

# Proposed Pricing
story.append(Paragraph('9. Proposed Pricing Tiers', h1_style))

price_data = [
    ['Plan', 'Monthly Fee', 'Included Volume', 'Overage', 'Effective/Seal'],
    ['Starter', 'EUR 50', '200', 'EUR 0.30', 'EUR 0.25'],
    ['Business', 'EUR 150', '1,000', 'EUR 0.18', 'EUR 0.15'],
    ['Enterprise', 'EUR 500', '5,000', 'EUR 0.12', 'EUR 0.10'],
    ['Volume', 'EUR 1,500', '20,000', 'EUR 0.08', 'EUR 0.075'],
    ['Strategic', 'Custom', '100k+', 'Negotiated', '~EUR 0.015']
]
t = Table(price_data, colWidths=[1.1*inch, 1*inch, 1.2*inch, 1*inch, 1.2*inch])
t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2874a6')),
                       ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                       ('FONTSIZE', (0, 0), (-1, -1), 8),
                       ('GRID', (0, 0), (-1, -1), 0.5, colors.grey)]))
story.append(t)

# Technical Architecture
story.append(Paragraph('10. Technical Architecture: CSC API', h1_style))
story.append(Paragraph('The Cloud Signature Consortium (CSC) API v2.2 is the foundation for B2B2B remote sealing, implementing a four corner architecture:', body_style))
story.append(Paragraph('- <b>Signature Application</b> - Partners system (ERP, CRM) initiating seal requests', small_style))
story.append(Paragraph('- <b>/signatures/signHash</b> - Core operation: accepts hash, returns signature. Document never leaves client', small_style))
story.append(Paragraph('- <b>Privacy by Design:</b> Client computes SHA-256 hash locally, sends only hash to SK', small_style))

# Recommendations
story.append(Paragraph('11. Key Recommendations', h1_style))
story.append(Paragraph('1. <b>Target API/M2M market first</b> - Do not compete with Dokobit in portal space', small_style))
story.append(Paragraph('2. <b>Lithuanian market priority</b> - Clearer legal framework than Estonia', small_style))
story.append(Paragraph('3. <b>ERP integration strategy</b> - Partner with SAP, Microsoft Dynamics, Odoo', small_style))
story.append(Paragraph('4. <b>Price at pivot point</b> - EUR 0.015/seal undercuts build option, removes operational headache', small_style))
story.append(Paragraph('5. <b>Developer-first experience</b> - Sandbox, SDKs, REST APIs, instant integration', small_style))
story.append(Paragraph('6. <b>Bundle timestamping</b> - SK owns timestamp authority = competitive advantage', small_style))

# Conclusion
story.append(Paragraph('12. Conclusion', h1_style))
story.append(Paragraph('The research validates a <b>significant market opportunity</b> for SK ID Solutions to launch a Qualified Remote E-Seal service. The key differentiator is <b>true M2M automation</b> - neither Baltic national providers nor most EU competitors offer fully automated qualified sealing without human intervention. The regulatory push from PSD2, ViDA, eFTI, and EHDS creates mandatory demand, while SK existing QTSP status and infrastructure provide competitive advantages in time-to-market and pricing.', body_style))

story.append(Spacer(1, 0.3*inch))
story.append(Paragraph('<i>Generated from: Baltic_E-Seal_Legal_Analysis, CSC-API-B2B2B-Remote-Sealing-Research-Report, eIDAS-qualified-certificates-under-psd2-faq, LT_LV_ESeal_Provider_Technical_Analysis, Remote_Qualified_Eseal_analysis, sector_regulatory_analysis, SK_ESeal_Survey_Framework</i>', small_style))

doc.build(story)
print('PDF created successfully at: G:/My Drive/SK_RE/SK_ESeal_Research_Summary.pdf')
