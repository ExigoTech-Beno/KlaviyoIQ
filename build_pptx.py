# -*- coding: utf-8 -*-
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

# Brand colours
INDIGO     = RGBColor(0x4C, 0x48, 0xE3)
BLUE       = RGBColor(0x18, 0x63, 0xDC)
PURPLE     = RGBColor(0x82, 0x42, 0xCC)
DARK       = RGBColor(0x1B, 0x19, 0x24)
WHITE      = RGBColor(0xFF, 0xFF, 0xFF)
MID_GREY   = RGBColor(0xCC, 0xCC, 0xCC)
LIGHT_GREY = RGBColor(0xF4, 0xF4, 0xF4)
ACCENT_RED = RGBColor(0xE7, 0x1F, 0x36)
FOOTER_BG  = RGBColor(0x0F, 0x0E, 0x18)
CARD_BG    = RGBColor(0x2A, 0x28, 0x38)
DIM_GREY   = RGBColor(0x80, 0x81, 0x84)

prs = Presentation()
prs.slide_width  = Inches(13.33)
prs.slide_height = Inches(7.5)
W = prs.slide_width
H = prs.slide_height
BLANK = prs.slide_layouts[6]
TOTAL = 16


def add_rect(slide, x, y, w, h, fill=None):
    s = slide.shapes.add_shape(1, x, y, w, h)
    s.line.fill.background()
    if fill:
        s.fill.solid()
        s.fill.fore_color.rgb = fill
    else:
        s.fill.background()
    return s


def add_text(slide, text, x, y, w, h,
             size=14, bold=False, color=WHITE,
             align=PP_ALIGN.LEFT, italic=False):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.size   = Pt(size)
    r.font.bold   = bold
    r.font.color.rgb = color
    r.font.italic = italic
    r.font.name   = 'Calibri'
    return tb


def dark_slide():
    sl = prs.slides.add_slide(BLANK)
    add_rect(sl, 0, 0, W, H, DARK)
    return sl


def accent_bar(slide, color=INDIGO):
    add_rect(slide, 0, 0, Inches(0.12), H, color)


def footer(slide, n):
    add_rect(slide, 0, H - Inches(0.4), W, Inches(0.4), FOOTER_BG)
    add_text(slide, 'exigotech.com.au  |  Technology Made Simple',
             Inches(0.3), H - Inches(0.36), Inches(7), Inches(0.3),
             size=8, color=DIM_GREY)
    add_text(slide, f'{n} / {TOTAL}',
             W - Inches(1.3), H - Inches(0.36), Inches(1.1), Inches(0.3),
             size=8, color=DIM_GREY, align=PP_ALIGN.RIGHT)


def tag(slide, label, color=INDIGO):
    add_rect(slide, Inches(0.25), Inches(0.18), Inches(2.8), Inches(0.36), color)
    add_text(slide, label.upper(),
             Inches(0.3), Inches(0.19), Inches(2.7), Inches(0.33),
             size=9, bold=True, color=WHITE, align=PP_ALIGN.CENTER)


def q_rows(slide, questions, accent=INDIGO, start_y=1.65, row_h=0.83, size=13):
    for i, q in enumerate(questions):
        y = Inches(start_y) + i * Inches(row_h)
        add_rect(slide, Inches(0.4), y, Inches(0.47), Inches(row_h * 0.7), accent)
        add_text(slide, str(i + 1),
                 Inches(0.4), y + Inches(0.06), Inches(0.47), Inches(0.4),
                 size=size, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        add_text(slide, q,
                 Inches(1.02), y + Inches(0.07), Inches(11.8), Inches(row_h * 0.8),
                 size=size, color=WHITE)


# ── SLIDE 1  Cover ─────────────────────────────────────────────────────────
sl = dark_slide()
add_rect(sl, 0, 0, Inches(0.52), H, INDIGO)
add_rect(sl, Inches(0.52), 0, Inches(0.09), H, BLUE)
add_text(sl, 'CONFIDENTIAL  |  PRE-ENGAGEMENT DISCOVERY',
         Inches(1.0), Inches(0.4), Inches(11), Inches(0.4),
         size=9, color=DIM_GREY, bold=True)
add_text(sl, 'Rodd & Gunn',
         Inches(1.0), Inches(1.5), Inches(10), Inches(1.2),
         size=54, bold=True, color=WHITE)
add_text(sl, 'Discovery & Strategy Briefing',
         Inches(1.0), Inches(2.75), Inches(10), Inches(0.7),
         size=28, color=INDIGO)
add_text(sl, 'Klaviyo Marketing Automation  |  Pre-Engagement Workshop',
         Inches(1.0), Inches(3.5), Inches(10), Inches(0.5),
         size=16, color=MID_GREY)
add_rect(sl, Inches(1.0), Inches(4.15), Inches(5), Inches(0.03), INDIGO)
add_text(sl, 'Prepared by Exigo Tech  |  exigotech.com.au',
         Inches(1.0), Inches(4.35), Inches(7), Inches(0.4),
         size=12, color=DIM_GREY)
add_text(sl, 'May 2026',
         Inches(1.0), Inches(4.8), Inches(4), Inches(0.35),
         size=12, color=DIM_GREY)
add_text(sl, 'EXIGOTECH',
         W - Inches(3.0), H - Inches(1.2), Inches(2.8), Inches(0.5),
         size=22, bold=True, color=INDIGO, align=PP_ALIGN.RIGHT)
add_text(sl, 'TECHNOLOGY MADE SIMPLE',
         W - Inches(3.0), H - Inches(0.72), Inches(2.8), Inches(0.35),
         size=8, color=DIM_GREY, align=PP_ALIGN.RIGHT)

# ── SLIDE 2  Agenda ──────────────────────────────────────────────────────
sl = dark_slide()
accent_bar(sl)
footer(sl, 2)
tag(sl, 'Agenda')
add_text(sl, "Today's Discovery Agenda",
         Inches(0.4), Inches(0.7), Inches(11), Inches(0.65),
         size=32, bold=True)

items = [
    ('01', 'About Exigo Tech',        'Who we are and how we work'),
    ('02', 'About Rodd & Gunn',       'What we know -- and what we want to confirm'),
    ('03', 'Current State',           'Email, SMS, tech stack & data maturity'),
    ('04', 'Customer Data',           'Profiles, segmentation & single customer view'),
    ('05', 'Automation & Flows',      "What's live, missing, or underperforming"),
    ('06', 'Loyalty & Lodge Bar',     'Unique opportunities for deeper engagement'),
    ('07', 'Multi-Region',            'Channels, compliance & localisation'),
    ('08', 'Goals & Success Metrics', 'What does winning look like for you?'),
]
cw = Inches(6.2)
for i, (num, title, sub) in enumerate(items):
    col = i % 2
    row = i // 2
    x = Inches(0.4) + col * cw
    y = Inches(1.55) + row * Inches(1.22)
    add_rect(sl, x, y, Inches(5.85), Inches(1.08), CARD_BG)
    add_rect(sl, x, y, Inches(0.08), Inches(1.08), INDIGO)
    add_text(sl, num,   x + Inches(0.16), y + Inches(0.1),  Inches(0.5),  Inches(0.4),
             size=17, bold=True, color=INDIGO)
    add_text(sl, title, x + Inches(0.66), y + Inches(0.08), Inches(5.0),  Inches(0.43),
             size=14, bold=True)
    add_text(sl, sub,   x + Inches(0.66), y + Inches(0.54), Inches(5.0),  Inches(0.43),
             size=11, color=MID_GREY)

# ── SLIDE 3  About Exigo Tech ────────────────────────────────────────────
sl = dark_slide()
accent_bar(sl)
footer(sl, 3)
tag(sl, '01 - About Exigo Tech')
add_text(sl, 'Technology Made Simple',
         Inches(0.4), Inches(0.7), Inches(12), Inches(0.65),
         size=32, bold=True)
add_text(sl, 'Exigo Tech enables businesses to unlock the power of technology to drive growth.',
         Inches(0.4), Inches(1.42), Inches(12), Inches(0.45),
         size=15, color=MID_GREY)

pillars = [
    ('AI & Automation',   'Generative AI, intelligent automation, agentic workflows'),
    ('Cloud & Azure',     'Cloud migration, infrastructure, Azure-native architecture'),
    ('Business Apps',     'CRM, marketing platforms, customer engagement technology'),
    ('Data & Analytics',  'Unified data strategy, dashboards, predictive insights'),
    ('Security',          'End-to-end security, compliance, and governance'),
    ('Consulting',        'Strategic advisory across IT, operations & digital transformation'),
]
for i, (t, d) in enumerate(pillars):
    col = i % 3
    row = i // 3
    x = Inches(0.4) + col * Inches(4.25)
    y = Inches(2.15) + row * Inches(1.95)
    add_rect(sl, x, y, Inches(3.95), Inches(1.75), CARD_BG)
    add_rect(sl, x, y, Inches(3.95), Inches(0.06), INDIGO)
    add_text(sl, t, x + Inches(0.15), y + Inches(0.14), Inches(3.6), Inches(0.45),
             size=13, bold=True, color=INDIGO)
    add_text(sl, d, x + Inches(0.15), y + Inches(0.62), Inches(3.6), Inches(1.0),
             size=11, color=MID_GREY)

# ── SLIDE 4  What We Know About R&G ─────────────────────────────────────
sl = dark_slide()
accent_bar(sl)
footer(sl, 4)
tag(sl, '02 - About Rodd & Gunn')
add_text(sl, 'What We Already Know',
         Inches(0.4), Inches(0.7), Inches(12), Inches(0.65),
         size=32, bold=True)
add_text(sl, "We've done our homework -- here's our understanding going into this session.",
         Inches(0.4), Inches(1.42), Inches(12), Inches(0.42),
         size=14, color=MID_GREY)

facts = [
    ('Founded',   '1946 NZ heritage brand, relaunched 1987. CEO Mike Beagley. Privately held.'),
    ('Scale',     '240+ locations, 13 countries. ~NZ$250M revenue, targeting NZ$450M by FY2027.'),
    ('Channels',  'Own stores, department concessions (Myer, Nordstrom, John Lewis), e-commerce, Lodge Bar hospitality.'),
    ('Tech',      'Salesforce Commerce Cloud. Salesforce Loyalty (planned). Airwallex payments. The Thoughtful Agency (AU perf. marketing).'),
    ('Ethos',     "No heavy discounting -- premium quality, timeless style, investment pieces. Two-year product guarantee."),
    ('Gaps',      'Loyalty programme needs evolution beyond 10% discount. Lodge Bar data largely disconnected. Wholesale customers invisible.'),
]
for i, (label, text) in enumerate(facts):
    y = Inches(2.05) + i * Inches(0.77)
    add_rect(sl, Inches(0.4),  y, Inches(1.7),  Inches(0.6), CARD_BG)
    add_text(sl, label, Inches(0.42), y + Inches(0.1), Inches(1.66), Inches(0.45),
             size=11, bold=True, color=INDIGO, align=PP_ALIGN.CENTER)
    add_text(sl, text, Inches(2.28), y + Inches(0.08), Inches(10.6), Inches(0.55),
             size=12, color=WHITE)

# ── SLIDE 5  Current Email Programme ─────────────────────────────────────
sl = dark_slide()
accent_bar(sl)
footer(sl, 5)
tag(sl, '03 - Current State')
add_text(sl, 'Current Email & CRM Programme',
         Inches(0.4), Inches(0.7), Inches(12), Inches(0.65),
         size=32, bold=True)
q_rows(sl, [
    'What does your current email marketing programme look like -- who owns it and how is it structured across regions?',
    'Which platform(s) are you using for email and SMS? How long have you been on them?',
    'How would you describe the maturity of your automation flows today?',
    'What does a typical month of email activity look like? (campaigns, flow triggers, send volume)',
    "What's working well right now that you'd want to protect or replicate?",
    "What's frustrating you most about your current setup?",
], accent=INDIGO)

# ── SLIDE 6  Tech Stack ───────────────────────────────────────────────────
sl = dark_slide()
accent_bar(sl)
footer(sl, 6)
tag(sl, '03 - Tech Stack')
add_text(sl, 'Technology Stack & Integrations',
         Inches(0.4), Inches(0.7), Inches(12), Inches(0.65),
         size=32, bold=True)
q_rows(sl, [
    "Walk us through your core tech stack -- ecommerce, CRM, loyalty, ESP, analytics, support, POS.",
    "You're on Salesforce Commerce Cloud -- is that one global instance, or separate instances per region?",
    "How does customer and order data currently flow between your ecommerce platform and your marketing tools?",
    "Do you have a single customer view today -- one profile consolidating online, in-store, concession, and hospitality?",
    "What does your data infrastructure look like -- CDP, data warehouse, or a single source of truth?",
    "How far along is the Salesforce Loyalty Management implementation?",
    "Are there legacy systems or data silos that have been difficult to bridge?",
], accent=BLUE, start_y=1.6, row_h=0.72, size=12)

# ── SLIDE 7  Customer Data ────────────────────────────────────────────────
sl = dark_slide()
accent_bar(sl, PURPLE)
footer(sl, 7)
tag(sl, '04 - Customer Data', PURPLE)
add_text(sl, 'Customer Data & Profiles',
         Inches(0.4), Inches(0.7), Inches(12), Inches(0.65),
         size=32, bold=True)
add_text(sl, 'For a brand of this scale, data quality is often the biggest hidden challenge.',
         Inches(0.4), Inches(1.42), Inches(12), Inches(0.4),
         size=14, color=MID_GREY, italic=True)
q_rows(sl, [
    'How many active subscribers do you have across email and SMS, and across which regions?',
    'How clean is your list -- do you know your % of active vs. unengaged vs. lapsed subscribers?',
    'How do you currently capture customer data in-store? Is POS data flowing to your marketing database?',
    'For concession locations (Nordstrom, Myer, John Lewis) -- do you capture any customer data from those sales?',
    'Do you have a unified customer ID linking in-store, online, and hospitality visits to a single profile?',
    'How do you handle customers who shop across multiple markets -- e.g., both Australia and the US?',
], accent=PURPLE, start_y=2.0, row_h=0.82)

# ── SLIDE 8  Segmentation ─────────────────────────────────────────────────
sl = dark_slide()
accent_bar(sl, PURPLE)
footer(sl, 8)
tag(sl, '04 - Segmentation', PURPLE)
add_text(sl, 'Segmentation & Personalisation',
         Inches(0.4), Inches(0.7), Inches(12), Inches(0.65),
         size=32, bold=True)
q_rows(sl, [
    'How are you segmenting your audience today -- and what are your most important segments?',
    'Are you doing RFM or lifecycle-based segmentation, or is it more demographic/campaign-based?',
    'How personalised is your current communication -- broad list sends, or highly targeted?',
    'Do you have visibility into predicted customer lifetime value or purchase probability scores?',
    'How do you differentiate messaging for first-time buyers versus loyal, high-LTV customers?',
    'With a multi-generational customer base, how are you tailoring messaging for different age cohorts?',
], accent=PURPLE)

# ── SLIDE 9  Automation & Flows ───────────────────────────────────────────
sl = dark_slide()
accent_bar(sl)
footer(sl, 9)
tag(sl, '05 - Automation & Flows')
add_text(sl, 'Automation Flows',
         Inches(0.4), Inches(0.7), Inches(12), Inches(0.65),
         size=32, bold=True)
q_rows(sl, [
    'Which automated flows do you currently have running?',
    'Which flows are driving the most revenue -- and which feel underperforming?',
    'How do your flows handle multi-region -- separate flows per market or global flows with conditional logic?',
    'Are flows connected to real-time purchase and browse behaviour, or primarily time-based?',
    'How are you handling post-purchase -- differentiated experience for first-time vs. repeat buyers?',
    'Do you have any flows connected to your Lodge Bar hospitality data?',
], accent=INDIGO)

# ── SLIDE 10  Lodge Bar ───────────────────────────────────────────────────
sl = dark_slide()
accent_bar(sl, BLUE)
footer(sl, 10)
tag(sl, '06 - Lodge Bar & Hospitality', BLUE)
add_text(sl, 'The Lodge Bar -- A Unique Data Opportunity',
         Inches(0.4), Inches(0.7), Inches(12), Inches(0.65),
         size=32, bold=True)
add_text(sl, "Most apparel brands don't have dining reservations as a customer event. This is uniquely powerful.",
         Inches(0.4), Inches(1.42), Inches(12), Inches(0.4),
         size=14, color=BLUE, italic=True)
q_rows(sl, [
    'What platform manages your Lodge Bar reservations and dining data -- OpenTable, Resy, SevenRooms?',
    'Is any hospitality data currently feeding into your marketing platform or CRM?',
    'Do you know what % of Lodge Bar diners also make a retail purchase during or after their visit?',
    'Have you explored triggering post-dining follow-up communications? What does that look like today?',
    'When a customer dines for the first time, do they automatically join your marketing database?',
], accent=BLUE, start_y=2.05, row_h=0.95)

# ── SLIDE 11  Loyalty ─────────────────────────────────────────────────────
sl = dark_slide()
accent_bar(sl)
footer(sl, 11)
tag(sl, '06 - Loyalty Programme')
add_text(sl, 'Loyalty Programme',
         Inches(0.4), Inches(0.7), Inches(12), Inches(0.65),
         size=32, bold=True)
q_rows(sl, [
    "Tell us about your loyalty programme today -- what's the structure and what do members receive?",
    "You've mentioned moving beyond the 10% discount mechanic -- what does a richer loyalty experience look like?",
    'How many active loyalty members do you have, and what is the split across regions?',
    'What is your current loyalty platform -- standalone or integrated into ecommerce and CRM?',
    'Are loyalty events (tier upgrades, milestones, birthdays) triggering automated communications?',
    'How do you handle loyalty across channels -- in-store, online, and concession purchases?',
    'What is your current loyalty programme engagement rate?',
], accent=INDIGO, start_y=1.58, row_h=0.71, size=12)

# ── SLIDE 12  Multi-Region & Compliance ──────────────────────────────────
sl = dark_slide()
accent_bar(sl, PURPLE)
footer(sl, 12)
tag(sl, '07 - Multi-Region & Compliance', PURPLE)
add_text(sl, 'Multi-Region Complexity & Compliance',
         Inches(0.4), Inches(0.7), Inches(12), Inches(0.65),
         size=32, bold=True)

# Left card
add_rect(sl, Inches(0.4),  Inches(1.55), Inches(5.9), Inches(5.5), CARD_BG)
add_rect(sl, Inches(0.4),  Inches(1.55), Inches(5.9), Inches(0.06), PURPLE)
add_text(sl, 'Multi-Region Operations',
         Inches(0.55), Inches(1.65), Inches(5.6), Inches(0.42),
         size=14, bold=True, color=PURPLE)
region_qs = [
    'Is your ESP setup one global account or per-region accounts?',
    'How do you manage campaign calendars across 13 countries with different seasonal peaks?',
    'How do you localise content -- translations, currency, region-specific events?',
    'How do you handle customers who shop across multiple markets?',
]
for i, q in enumerate(region_qs):
    add_text(sl, f'{i+1}.  {q}',
             Inches(0.55), Inches(2.2) + i * Inches(1.0), Inches(5.6), Inches(0.85),
             size=12, color=WHITE)

# Right card
add_rect(sl, Inches(6.7),  Inches(1.55), Inches(6.2), Inches(5.5), CARD_BG)
add_rect(sl, Inches(6.7),  Inches(1.55), Inches(6.2), Inches(0.06), BLUE)
add_text(sl, 'Compliance & Deliverability',
         Inches(6.85), Inches(1.65), Inches(5.9), Inches(0.42),
         size=14, bold=True, color=BLUE)
compliance_qs = [
    'Is your sending domain fully authenticated (SPF, DKIM, DMARC) across all regional domains?',
    'Have you experienced deliverability issues -- inbox placement problems or elevated bounce rates?',
    'How do you manage consent across AU/NZ (Spam Act), UK (GDPR), US (CAN-SPAM), and Canada (CASL)?',
    'Do you have a formal data retention and suppression policy for lapsed subscribers?',
]
for i, q in enumerate(compliance_qs):
    add_text(sl, f'{i+1}.  {q}',
             Inches(6.85), Inches(2.2) + i * Inches(1.0), Inches(5.9), Inches(0.85),
             size=12, color=WHITE)

# ── SLIDE 13  SMS & Channels ──────────────────────────────────────────────
sl = dark_slide()
accent_bar(sl, BLUE)
footer(sl, 13)
tag(sl, '03 - SMS & Channels', BLUE)
add_text(sl, 'SMS, Channels & Content',
         Inches(0.4), Inches(0.7), Inches(12), Inches(0.65),
         size=32, bold=True)
q_rows(sl, [
    'Are you currently using SMS as a marketing channel? If so, in which regions?',
    'How did you build your SMS consent list -- is it separate from your email opt-in?',
    'Which channels are you finding most effective for driving revenue today?',
    'Do you have a mobile app -- and if so, does it have its own push notification stream?',
    'How do you manage your campaign calendar -- centralised or run independently by each region?',
    "How do you balance promotional vs. brand/content campaigns given your no-heavy-discounting ethos?",
    'Who creates email content -- in-house, agency, or a combination?',
], accent=BLUE, start_y=1.58, row_h=0.71, size=12)

# ── SLIDE 14  Goals & KPIs ────────────────────────────────────────────────
sl = dark_slide()
accent_bar(sl)
footer(sl, 14)
tag(sl, '08 - Goals & Success Metrics')
add_text(sl, 'Goals, KPIs & Success Metrics',
         Inches(0.4), Inches(0.7), Inches(12), Inches(0.65),
         size=32, bold=True)
q_rows(sl, [
    'What does success look like for this engagement -- what are your top 2-3 outcomes?',
    'Are you currently measuring revenue attributed to email and SMS? What is that number today?',
    'What are your targets for owned channel revenue contribution as a % of total revenue?',
    'How do you currently measure and report on email performance across the business?',
    'Is there a growth target tied specifically to retention or repeat purchase rate?',
    'What does the board or CEO care about most regarding digital marketing performance?',
    "What's your timeline and investment appetite for this initiative?",
], accent=INDIGO, start_y=1.58, row_h=0.71, size=12)

# ── SLIDE 15  Quick Diagnostic ────────────────────────────────────────────
sl = dark_slide()
accent_bar(sl, ACCENT_RED)
footer(sl, 15)
tag(sl, 'Quick Diagnostic', ACCENT_RED)
add_text(sl, 'The 6 Most Revealing Questions',
         Inches(0.4), Inches(0.7), Inches(12), Inches(0.65),
         size=32, bold=True)
add_text(sl, 'If time is short -- these 6 questions reveal the most about maturity, gaps, and opportunity.',
         Inches(0.4), Inches(1.42), Inches(12), Inches(0.4),
         size=14, color=MID_GREY, italic=True)

diagnostics = [
    ('Do you have a single customer view today?',
     'Tells us everything about their data maturity instantly.'),
    ('What % of revenue is driven by email and SMS?',
     'Reveals the gap vs. potential -- and how much is left on the table.'),
    ('Which flows are live, and which are driving revenue?',
     "Shows automation maturity and where quick wins sit."),
    ('Is your Lodge Bar data connected to your marketing platform?',
     "Their biggest unique opportunity -- most competitors can't match this."),
    ('Do you know who buys through Nordstrom, Myer, or John Lewis?',
     'Exposes the wholesale blind spot -- significant revenue with unknown customers.'),
    ("What's frustrating you most about your current setup?",
     'Opens honest conversation and surfaces real pain points quickly.'),
]
for i, (q, insight) in enumerate(diagnostics):
    col = i % 2
    row = i // 2
    x = Inches(0.4) + col * Inches(6.45)
    y = Inches(2.0) + row * Inches(1.6)
    add_rect(sl, x, y, Inches(6.15), Inches(1.45), CARD_BG)
    add_rect(sl, x, y, Inches(0.06), Inches(1.45), ACCENT_RED)
    add_text(sl, q,
             x + Inches(0.2), y + Inches(0.1), Inches(5.75), Inches(0.55),
             size=13, bold=True)
    add_text(sl, f'Why: {insight}',
             x + Inches(0.2), y + Inches(0.72), Inches(5.75), Inches(0.6),
             size=11, color=MID_GREY, italic=True)

# ── SLIDE 16  Next Steps ──────────────────────────────────────────────────
sl = dark_slide()
add_rect(sl, 0, 0, Inches(0.52), H, INDIGO)
add_rect(sl, Inches(0.52), 0, Inches(0.09), H, BLUE)
footer(sl, 16)
add_text(sl, 'Next Steps',
         Inches(1.0), Inches(1.1), Inches(10), Inches(0.8),
         size=38, bold=True)

steps = [
    ('01', 'Discovery Session Debrief',   'We consolidate responses and identify key gaps and opportunities.'),
    ('02', 'Current State Audit',         'Review of existing account, flows, data quality, and integration points.'),
    ('03', 'Strategy Recommendation',     'Tailored Klaviyo roadmap -- quick wins, 90-day plan, and long-term vision.'),
    ('04', 'Commercial Proposal',         'Scope, investment, timeline, and team structure for the engagement.'),
]
for i, (num, title, desc) in enumerate(steps):
    y = Inches(2.2) + i * Inches(1.0)
    add_rect(sl, Inches(1.0), y, Inches(0.55), Inches(0.7), INDIGO)
    add_text(sl, num,
             Inches(1.0), y + Inches(0.12), Inches(0.55), Inches(0.48),
             size=16, bold=True, align=PP_ALIGN.CENTER)
    add_text(sl, title,
             Inches(1.72), y + Inches(0.05), Inches(10.5), Inches(0.4),
             size=14, bold=True)
    add_text(sl, desc,
             Inches(1.72), y + Inches(0.43), Inches(10.5), Inches(0.36),
             size=12, color=MID_GREY)

add_rect(sl, Inches(1.0), Inches(6.5), Inches(5), Inches(0.03), INDIGO)
add_text(sl, 'exigotech.com.au  |  Technology Made Simple',
         Inches(1.0), Inches(6.6), Inches(8), Inches(0.4),
         size=12, color=DIM_GREY)

# ── Save ──────────────────────────────────────────────────────────────────
out = r'C:\Projects\Frontier Thinking\KlaviyoStrategy\Client_Research\Rodd & Gunn - Discovery Presentation.pptx'
prs.save(out)
print(f'Saved: {out}')
