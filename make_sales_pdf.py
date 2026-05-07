from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT

W, H = A4

def style(name, **kw):
    return ParagraphStyle(name, **kw)

# ========== EDITH PDF ==========
def make_edith():
    doc = SimpleDocTemplate("/sdcard/sprizen/outputs/EDITH_Sales.pdf",
        pagesize=A4, leftMargin=0.7*inch, rightMargin=0.7*inch,
        topMargin=0.5*inch, bottomMargin=0.5*inch)

    title_s = style('t', fontSize=28, textColor=colors.HexColor('#0a0a0a'), alignment=TA_CENTER, fontName='Helvetica-Bold', spaceAfter=4)
    sub_s = style('s', fontSize=13, textColor=colors.HexColor('#2ecc71'), alignment=TA_CENTER, spaceAfter=4)
    price_s = style('p', fontSize=36, textColor=colors.HexColor('#2ecc71'), alignment=TA_CENTER, fontName='Helvetica-Bold', spaceAfter=4)
    tag_s = style('tg', fontSize=11, textColor=colors.HexColor('#666666'), alignment=TA_CENTER, spaceAfter=16)
    head_s = style('h', fontSize=13, textColor=colors.HexColor('#0a0a0a'), fontName='Helvetica-Bold', spaceAfter=6, spaceBefore=12)
    body_s = style('b', fontSize=11, textColor=colors.HexColor('#333333'), spaceAfter=5, leading=16)
    feature_s = style('f', fontSize=11, textColor=colors.HexColor('#0a0a0a'), spaceAfter=5, leading=16, leftIndent=10)
    warn_s = style('w', fontSize=10, textColor=colors.HexColor('#e74c3c'), spaceAfter=5, leading=14, leftIndent=10)
    foot_s = style('fo', fontSize=9, textColor=colors.grey, alignment=TA_CENTER)

    s = []

    # Header
    s.append(Spacer(1, 0.1*inch))
    s.append(Paragraph("EDITH", title_s))
    s.append(Paragraph("Starter AI Telegram Bot", sub_s))
    s.append(Paragraph("$90", price_s))
    s.append(Paragraph("One-time payment — No monthly fees", tag_s))
    s.append(HRFlowable(width="100%", thickness=3, color=colors.HexColor('#2ecc71')))
    s.append(Spacer(1, 0.15*inch))

    # Negative first (psychology)
    s.append(Paragraph("Seedhi baat:", head_s))
    s.append(Paragraph("$90 sasta nahi hai — hum jaante hain.", body_s))
    s.append(Paragraph("Magar socho — ek developer ko hire karo toh $500+ lagenge. Aur woh baar baar paisa maangega. EDITH ek baar lo — lifetime kaam karo.", body_s))
    s.append(Spacer(1, 0.1*inch))
    s.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#eeeeee')))

    # What you get
    s.append(Paragraph("EDITH mein kya milega:", head_s))
    features = [
        "✅ Custom Telegram Bot — sirf tumhara",
        "✅ Local AI Model (qwen2.5:0.5b) — internet ke bina kaam karta hai",
        "✅ Basic Commands — /start /help /ai",
        "✅ Auto AI Reply System",
        "✅ Clean Python Script — source code tumhara",
        "✅ Setup Guide PDF",
        "✅ 3 Days Delivery",
        "✅ 1 Revision",
    ]
    for f in features:
        s.append(Paragraph(f, feature_s))

    s.append(Spacer(1, 0.1*inch))
    s.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#eeeeee')))

    # What NOT included
    s.append(Paragraph("EDITH mein kya nahi hai:", head_s))
    not_features = [
        "❌ Memory / Notes system nahi",
        "❌ Multi-model routing nahi",
        "❌ Fiverr/Payment manager nahi",
        "❌ Web search nahi",
        "❌ Custom personality nahi",
    ]
    for f in not_features:
        s.append(Paragraph(f, warn_s))

    s.append(Spacer(1, 0.1*inch))
    s.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#eeeeee')))

    # Delivery
    s.append(Paragraph("Delivery process:", head_s))
    steps = [
        "1. Order confirm karo",
        "2. Requirements bhejo",
        "3. 3 din mein ready",
        "4. Script + Guide milegi",
        "5. Setup mein help milegi",
    ]
    for st in steps:
        s.append(Paragraph(st, body_s))

    s.append(Spacer(1, 0.1*inch))
    s.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#eeeeee')))

    # Upgrade option
    s.append(Paragraph("Aur chahiye?", head_s))
    s.append(Paragraph("JARVIS ($150) mein memory, web search, aur custom personality milti hai.", body_s))
    s.append(Paragraph("CUSTOM ($300) mein pura system apne hisaab se milta hai.", body_s))

    s.append(Spacer(1, 0.15*inch))
    s.append(HRFlowable(width="100%", thickness=3, color=colors.HexColor('#2ecc71')))
    s.append(Spacer(1, 0.1*inch))
    s.append(Paragraph("Order karo: fiverr.com/s/8zLp", style('cta', fontSize=14, textColor=colors.HexColor('#2ecc71'), alignment=TA_CENTER, fontName='Helvetica-Bold')))
    s.append(Paragraph("Questions? Telegram: @Ultron_Sprizen_bot", foot_s))
    s.append(Paragraph("By Zaid Khan | SprizenTech", foot_s))

    doc.build(s)
    print("EDITH PDF ready!")

# ========== JARVIS PDF ==========
def make_jarvis():
    doc = SimpleDocTemplate("/sdcard/sprizen/outputs/JARVIS_Sales.pdf",
        pagesize=A4, leftMargin=0.7*inch, rightMargin=0.7*inch,
        topMargin=0.5*inch, bottomMargin=0.5*inch)

    title_s = style('t2', fontSize=28, textColor=colors.HexColor('#0a0a0a'), alignment=TA_CENTER, fontName='Helvetica-Bold', spaceAfter=4)
    sub_s = style('s2', fontSize=13, textColor=colors.HexColor('#3498db'), alignment=TA_CENTER, spaceAfter=4)
    price_s = style('p2', fontSize=36, textColor=colors.HexColor('#3498db'), alignment=TA_CENTER, fontName='Helvetica-Bold', spaceAfter=4)
    tag_s = style('tg2', fontSize=11, textColor=colors.HexColor('#666666'), alignment=TA_CENTER, spaceAfter=4)
    popular_s = style('pop', fontSize=13, textColor=colors.white, backColor=colors.HexColor('#3498db'), alignment=TA_CENTER, fontName='Helvetica-Bold', spaceAfter=12)
    head_s = style('h2', fontSize=13, textColor=colors.HexColor('#0a0a0a'), fontName='Helvetica-Bold', spaceAfter=6, spaceBefore=12)
    body_s = style('b2', fontSize=11, textColor=colors.HexColor('#333333'), spaceAfter=5, leading=16)
    feature_s = style('f2', fontSize=11, textColor=colors.HexColor('#0a0a0a'), spaceAfter=5, leading=16, leftIndent=10)
    warn_s = style('w2', fontSize=10, textColor=colors.HexColor('#e74c3c'), spaceAfter=5, leading=14, leftIndent=10)
    foot_s = style('fo2', fontSize=9, textColor=colors.grey, alignment=TA_CENTER)

    s = []

    s.append(Spacer(1, 0.1*inch))
    s.append(Paragraph("JARVIS", title_s))
    s.append(Paragraph("Smart AI Bot — Most Popular", sub_s))
    s.append(Paragraph("$150", price_s))
    s.append(Paragraph("One-time payment — No monthly fees", tag_s))
    s.append(Paragraph("⭐ MOST POPULAR CHOICE ⭐", popular_s))
    s.append(HRFlowable(width="100%", thickness=3, color=colors.HexColor('#3498db')))
    s.append(Spacer(1, 0.15*inch))

    s.append(Paragraph("Seedhi baat:", head_s))
    s.append(Paragraph("$150 — haan thoda zyada hai EDITH se.", body_s))
    s.append(Paragraph("Magar JARVIS sirf bot nahi hai — yeh ek smart assistant hai. Memory hai, web search hai, custom personality hai. Ek baar setup karo — saalon kaam karo.", body_s))
    s.append(Spacer(1, 0.1*inch))
    s.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#eeeeee')))

    s.append(Paragraph("JARVIS mein kya milega:", head_s))
    features = [
        "✅ Custom Telegram Bot — sirf tumhara",
        "✅ 2 AI Models — Fast + Smart auto-switch",
        "✅ Memory System — notes, tasks save karta hai",
        "✅ Web Search — internet se jawab dhundta hai",
        "✅ Custom Personality — tumhari marzi ka naam/style",
        "✅ WhatsApp integration support",
        "✅ Advanced Commands system",
        "✅ Detailed Code Comments",
        "✅ Setup Guide PDF",
        "✅ 5 Days Delivery",
        "✅ 2 Revisions",
    ]
    for f in features:
        s.append(Paragraph(f, feature_s))

    s.append(Spacer(1, 0.1*inch))
    s.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#eeeeee')))

    s.append(Paragraph("JARVIS mein kya nahi hai:", head_s))
    not_features = [
        "❌ 3-Model routing nahi (sirf 2)",
        "❌ Fiverr/Payment manager nahi",
        "❌ Multi-platform deployment nahi",
        "❌ Enterprise level customization nahi",
    ]
    for f in not_features:
        s.append(Paragraph(f, warn_s))

    s.append(Spacer(1, 0.1*inch))
    s.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#eeeeee')))

    s.append(Paragraph("Delivery process:", head_s))
    steps = [
        "1. Order confirm karo",
        "2. Bot ka naam + personality batao",
        "3. 5 din mein ready",
        "4. Script + Guide + Support milegi",
    ]
    for st in steps:
        s.append(Paragraph(st, body_s))

    s.append(Spacer(1, 0.1*inch))
    s.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#eeeeee')))

    s.append(Paragraph("Aur zyada chahiye?", head_s))
    s.append(Paragraph("CUSTOM ($300) mein pura system tumhare hisaab se milta hai — Ultron level AI secretary bhi!", body_s))

    s.append(Spacer(1, 0.15*inch))
    s.append(HRFlowable(width="100%", thickness=3, color=colors.HexColor('#3498db')))
    s.append(Spacer(1, 0.1*inch))
    s.append(Paragraph("Order karo: fiverr.com/s/8zLp", style('cta2', fontSize=14, textColor=colors.HexColor('#3498db'), alignment=TA_CENTER, fontName='Helvetica-Bold')))
    s.append(Paragraph("Questions? Telegram: @Ultron_Sprizen_bot", foot_s))
    s.append(Paragraph("By Zaid Khan | SprizenTech", foot_s))

    doc.build(s)
    print("JARVIS PDF ready!")

# ========== CUSTOM PDF ==========
def make_custom():
    doc = SimpleDocTemplate("/sdcard/sprizen/outputs/CUSTOM_Sales.pdf",
        pagesize=A4, leftMargin=0.7*inch, rightMargin=0.7*inch,
        topMargin=0.5*inch, bottomMargin=0.5*inch)

    title_s = style('t3', fontSize=28, textColor=colors.HexColor('#0a0a0a'), alignment=TA_CENTER, fontName='Helvetica-Bold', spaceAfter=4)
    sub_s = style('s3', fontSize=13, textColor=colors.HexColor('#f39c12'), alignment=TA_CENTER, spaceAfter=4)
    price_s = style('p3', fontSize=36, textColor=colors.HexColor('#f39c12'), alignment=TA_CENTER, fontName='Helvetica-Bold', spaceAfter=4)
    tag_s = style('tg3', fontSize=11, textColor=colors.HexColor('#666666'), alignment=TA_CENTER, spaceAfter=4)
    premium_s = style('pr', fontSize=13, textColor=colors.white, backColor=colors.HexColor('#f39c12'), alignment=TA_CENTER, fontName='Helvetica-Bold', spaceAfter=12)
    head_s = style('h3', fontSize=13, textColor=colors.HexColor('#0a0a0a'), fontName='Helvetica-Bold', spaceAfter=6, spaceBefore=12)
    body_s = style('b3', fontSize=11, textColor=colors.HexColor('#333333'), spaceAfter=5, leading=16)
    feature_s = style('f3', fontSize=11, textColor=colors.HexColor('#0a0a0a'), spaceAfter=5, leading=16, leftIndent=10)
    foot_s = style('fo3', fontSize=9, textColor=colors.grey, alignment=TA_CENTER)

    s = []

    s.append(Spacer(1, 0.1*inch))
    s.append(Paragraph("CUSTOM", title_s))
    s.append(Paragraph("Your AI Bot — Built Your Way", sub_s))
    s.append(Paragraph("$300", price_s))
    s.append(Paragraph("One-time payment — Everything included", tag_s))
    s.append(Paragraph("👑 PREMIUM — FULL CONTROL 👑", premium_s))
    s.append(HRFlowable(width="100%", thickness=3, color=colors.HexColor('#f39c12')))
    s.append(Spacer(1, 0.15*inch))

    s.append(Paragraph("Seedhi baat:", head_s))
    s.append(Paragraph("$300 — yeh sabse mehnga package hai. Aur hona bhi chahiye.", body_s))
    s.append(Paragraph("Kyunki CUSTOM mein tum boss ho. Har cheez tumhare hisaab se banti hai. Naam, personality, features, platform — sab tumhari marzi. Aur ek baar buy karo — lifetime tumhara hai.", body_s))
    s.append(Spacer(1, 0.1*inch))
    s.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#eeeeee')))

    s.append(Paragraph("CUSTOM mein kya milega:", head_s))
    features = [
        "✅ Pura Custom Bot — tumhara naam, tumhari style",
        "✅ 3 AI Models — Fast + Code + Deep (auto-switch)",
        "✅ Personal AI Secretary System (Ultron level)",
        "✅ Memory — Notes, Tasks, Reminders",
        "✅ Fiverr Order + Payment Manager",
        "✅ Client Database System",
        "✅ Web Search Integration",
        "✅ Multi-platform — Telegram + WhatsApp",
        "✅ OpenClaw MCP Server support",
        "✅ Complete Source Code",
        "✅ Detailed Documentation",
        "✅ Setup Guide PDF",
        "✅ 7 Days Delivery",
        "✅ 3 Revisions",
        "✅ After-delivery support",
    ]
    for f in features:
        s.append(Paragraph(f, feature_s))

    s.append(Spacer(1, 0.1*inch))
    s.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#eeeeee')))

    s.append(Paragraph("Process kya hoga:", head_s))
    steps = [
        "1. Order confirm karo",
        "2. Hum discuss karenge — kya chahiye exactly",
        "3. Requirements document banayenge",
        "4. Development shuru",
        "5. Updates milte rahenge",
        "6. 7 din mein delivery",
        "7. Setup + Support included",
    ]
    for st in steps:
        s.append(Paragraph(st, body_s))

    s.append(Spacer(1, 0.1*inch))
    s.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#eeeeee')))

    s.append(Paragraph("Bade projects ke liye:", head_s))
    s.append(Paragraph("Enterprise level system chahiye? $1500-2000 ka custom quote milega. Direct baat karo.", body_s))

    s.append(Spacer(1, 0.15*inch))
    s.append(HRFlowable(width="100%", thickness=3, color=colors.HexColor('#f39c12')))
    s.append(Spacer(1, 0.1*inch))
    s.append(Paragraph("Order karo: fiverr.com/s/8zLp", style('cta3', fontSize=14, textColor=colors.HexColor('#f39c12'), alignment=TA_CENTER, fontName='Helvetica-Bold')))
    s.append(Paragraph("Direct baat: Telegram: @Ultron_Sprizen_bot", foot_s))
    s.append(Paragraph("By Zaid Khan | SprizenTech", foot_s))

    doc.build(s)
    print("CUSTOM PDF ready!")

print("Sales PDFs ban rahe hain...")
make_edith()
make_jarvis()
make_custom()
print("Teeno Sales PDF ready! /sdcard/sprizen/outputs/ mein check karo!")
