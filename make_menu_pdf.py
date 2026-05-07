from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT

def make_menu():
    doc = SimpleDocTemplate("/sdcard/sprizen/outputs/SprizenTech_Menu.pdf",
        pagesize=A4, leftMargin=0.4*inch, rightMargin=0.4*inch,
        topMargin=0.4*inch, bottomMargin=0.4*inch)

    s = []

    # ===== HEADER =====
    s.append(Paragraph("SPRIZENTECH", ParagraphStyle('h', fontSize=32, textColor=colors.HexColor('#ffffff'), backColor=colors.HexColor('#0a0a0a'), alignment=TA_CENTER, fontName='Helvetica-Bold', spaceAfter=0, spaceBefore=0, leading=40)))
    s.append(Paragraph("AI Bot Ecosystem — Choose Your Package", ParagraphStyle('hs', fontSize=12, textColor=colors.HexColor('#f39c12'), backColor=colors.HexColor('#0a0a0a'), alignment=TA_CENTER, spaceAfter=0, leading=20)))
    s.append(Paragraph("By Zaid Khan | fiverr.com/s/8zLp | @Sprizentech_bot", ParagraphStyle('hss', fontSize=9, textColor=colors.HexColor('#888888'), backColor=colors.HexColor('#0a0a0a'), alignment=TA_CENTER, spaceAfter=8, leading=18)))

    s.append(Spacer(1, 0.15*inch))

    # ===== PRICING TABLE =====
    pricing = [
        # Header row
        [
            Paragraph("🤖 EDITH", ParagraphStyle('ph', fontSize=16, textColor=colors.white, fontName='Helvetica-Bold', alignment=TA_CENTER)),
            Paragraph("🧠 JARVIS", ParagraphStyle('ph2', fontSize=16, textColor=colors.white, fontName='Helvetica-Bold', alignment=TA_CENTER)),
            Paragraph("👑 CUSTOM", ParagraphStyle('ph3', fontSize=16, textColor=colors.white, fontName='Helvetica-Bold', alignment=TA_CENTER)),
        ],
        # Price row
        [
            Paragraph("$90", ParagraphStyle('pr', fontSize=28, textColor=colors.HexColor('#2ecc71'), fontName='Helvetica-Bold', alignment=TA_CENTER)),
            Paragraph("$150", ParagraphStyle('pr2', fontSize=28, textColor=colors.HexColor('#3498db'), fontName='Helvetica-Bold', alignment=TA_CENTER)),
            Paragraph("$300", ParagraphStyle('pr3', fontSize=28, textColor=colors.HexColor('#f39c12'), fontName='Helvetica-Bold', alignment=TA_CENTER)),
        ],
        # Subtitle
        [
            Paragraph("Starter Bot", ParagraphStyle('ps', fontSize=10, textColor=colors.HexColor('#aaaaaa'), alignment=TA_CENTER)),
            Paragraph("⭐ Most Popular", ParagraphStyle('ps2', fontSize=10, textColor=colors.HexColor('#f39c12'), alignment=TA_CENTER, fontName='Helvetica-Bold')),
            Paragraph("Full Control", ParagraphStyle('ps3', fontSize=10, textColor=colors.HexColor('#aaaaaa'), alignment=TA_CENTER)),
        ],
    ]

    pt = Table(pricing, colWidths=[2.2*inch, 2.2*inch, 2.2*inch])
    pt.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#1a1a2e')),
        ('BACKGROUND', (1,0), (1,-1), colors.HexColor('#16213e')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#333333')),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('LINEABOVE', (0,0), (-1,0), 3, colors.HexColor('#f39c12')),
    ]))
    s.append(pt)
    s.append(Spacer(1, 0.12*inch))

    # ===== FEATURES TABLE =====
    f_header = [
        Paragraph("Features", ParagraphStyle('fh', fontSize=11, textColor=colors.white, fontName='Helvetica-Bold', alignment=TA_LEFT)),
        Paragraph("EDITH", ParagraphStyle('fh1', fontSize=11, textColor=colors.HexColor('#2ecc71'), fontName='Helvetica-Bold', alignment=TA_CENTER)),
        Paragraph("JARVIS", ParagraphStyle('fh2', fontSize=11, textColor=colors.HexColor('#3498db'), fontName='Helvetica-Bold', alignment=TA_CENTER)),
        Paragraph("CUSTOM", ParagraphStyle('fh3', fontSize=11, textColor=colors.HexColor('#f39c12'), fontName='Helvetica-Bold', alignment=TA_CENTER)),
    ]

    def row(feature, e, j, c, highlight=False):
        bg = colors.HexColor('#1a1a2e') if not highlight else colors.HexColor('#16213e')
        fs = 10
        return [
            Paragraph(feature, ParagraphStyle('fr', fontSize=fs, textColor=colors.HexColor('#cccccc'), alignment=TA_LEFT)),
            Paragraph(e, ParagraphStyle('fe', fontSize=fs, textColor=colors.HexColor('#2ecc71') if e=="✅" else colors.HexColor('#e74c3c'), alignment=TA_CENTER, fontName='Helvetica-Bold')),
            Paragraph(j, ParagraphStyle('fj', fontSize=fs, textColor=colors.HexColor('#3498db') if j=="✅" else colors.HexColor('#e74c3c'), alignment=TA_CENTER, fontName='Helvetica-Bold')),
            Paragraph(c, ParagraphStyle('fc', fontSize=fs, textColor=colors.HexColor('#f39c12') if c=="✅" else colors.HexColor('#e74c3c'), alignment=TA_CENTER, fontName='Helvetica-Bold')),
        ]

    features_data = [
        f_header,
        row("Custom Telegram Bot", "✅", "✅", "✅"),
        row("Local AI Model", "✅", "✅", "✅", True),
        row("Basic Commands (/start /ai)", "✅", "✅", "✅"),
        row("Auto AI Reply", "✅", "✅", "✅", True),
        row("Source Code Included", "✅", "✅", "✅"),
        row("Memory / Notes System", "❌", "✅", "✅", True),
        row("Web Search", "❌", "✅", "✅"),
        row("Custom Personality", "❌", "✅", "✅", True),
        row("Multi-Model Routing", "❌", "❌", "✅"),
        row("Fiverr/Payment Manager", "❌", "❌", "✅", True),
        row("Client Database", "❌", "❌", "✅"),
        row("Multi-Platform Support", "❌", "❌", "✅", True),
        row("OpenClaw MCP Server", "❌", "❌", "✅"),
        row("Detailed Documentation", "❌", "✅", "✅", True),
        row("After-delivery Support", "❌", "❌", "✅"),
    ]

    delivery_row = [
        Paragraph("Delivery", ParagraphStyle('dr', fontSize=10, textColor=colors.HexColor('#cccccc'), alignment=TA_LEFT)),
        Paragraph("3 Days", ParagraphStyle('de', fontSize=10, textColor=colors.HexColor('#2ecc71'), alignment=TA_CENTER)),
        Paragraph("5 Days", ParagraphStyle('dj', fontSize=10, textColor=colors.HexColor('#3498db'), alignment=TA_CENTER)),
        Paragraph("7 Days", ParagraphStyle('dc', fontSize=10, textColor=colors.HexColor('#f39c12'), alignment=TA_CENTER)),
    ]
    revision_row = [
        Paragraph("Revisions", ParagraphStyle('rr', fontSize=10, textColor=colors.HexColor('#cccccc'), alignment=TA_LEFT)),
        Paragraph("1", ParagraphStyle('re', fontSize=10, textColor=colors.HexColor('#2ecc71'), alignment=TA_CENTER)),
        Paragraph("2", ParagraphStyle('rj', fontSize=10, textColor=colors.HexColor('#3498db'), alignment=TA_CENTER)),
        Paragraph("3", ParagraphStyle('rc', fontSize=10, textColor=colors.HexColor('#f39c12'), alignment=TA_CENTER)),
    ]

    features_data.append(delivery_row)
    features_data.append(revision_row)

    ft = Table(features_data, colWidths=[2.5*inch, 1.3*inch, 1.3*inch, 1.3*inch])
    
    table_style = [
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0a0a0a')),
        ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#333333')),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('LINEABOVE', (0,0), (-1,0), 2, colors.HexColor('#f39c12')),
        ('LINEBELOW', (0,-1), (-1,-1), 2, colors.HexColor('#f39c12')),
    ]
    
    for i in range(1, len(features_data)):
        if i % 2 == 0:
            table_style.append(('BACKGROUND', (0,i), (-1,i), colors.HexColor('#16213e')))
        else:
            table_style.append(('BACKGROUND', (0,i), (-1,i), colors.HexColor('#1a1a2e')))
    
    # Highlight JARVIS column
    table_style.append(('BACKGROUND', (2,0), (2,-1), colors.HexColor('#0d1b2a')))
    table_style.append(('LINEBEFORE', (2,0), (2,-1), 1.5, colors.HexColor('#3498db')))
    table_style.append(('LINEAFTER', (2,0), (2,-1), 1.5, colors.HexColor('#3498db')))

    ft.setStyle(TableStyle(table_style))
    s.append(ft)
    s.append(Spacer(1, 0.12*inch))

    # ===== PSYCHOLOGY SECTION =====
    psych_data = [
        [
            Paragraph("Mehnga lagta hai?", ParagraphStyle('pp', fontSize=10, textColor=colors.HexColor('#e74c3c'), fontName='Helvetica-Bold', alignment=TA_CENTER)),
            Paragraph("Sahi choice karo:", ParagraphStyle('pp2', fontSize=10, textColor=colors.HexColor('#2ecc71'), fontName='Helvetica-Bold', alignment=TA_CENTER)),
        ],
        [
            Paragraph("Ek developer hire karo = $500+\nHar mahine maintenance = $50+\nLifetime cost = $1000+", ParagraphStyle('pb', fontSize=9, textColor=colors.HexColor('#aaaaaa'), alignment=TA_CENTER, leading=14)),
            Paragraph("SprizenTech = One-time\nNo hidden fees\nLifetime yours", ParagraphStyle('pb2', fontSize=9, textColor=colors.HexColor('#2ecc71'), alignment=TA_CENTER, leading=14)),
        ],
    ]
    
    pst = Table(psych_data, colWidths=[3.3*inch, 3.3*inch])
    pst.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,-1), colors.HexColor('#1a0a0a')),
        ('BACKGROUND', (1,0), (1,-1), colors.HexColor('#0a1a0a')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#333333')),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
    ]))
    s.append(pst)
    s.append(Spacer(1, 0.12*inch))

    # ===== FOOTER CTA =====
    cta_data = [[
        Paragraph("EDITH — $90", ParagraphStyle('ca', fontSize=12, textColor=colors.HexColor('#2ecc71'), fontName='Helvetica-Bold', alignment=TA_CENTER)),
        Paragraph("JARVIS — $150 ⭐", ParagraphStyle('cb', fontSize=12, textColor=colors.HexColor('#f39c12'), fontName='Helvetica-Bold', alignment=TA_CENTER)),
        Paragraph("CUSTOM — $300", ParagraphStyle('cc', fontSize=12, textColor=colors.HexColor('#f39c12'), fontName='Helvetica-Bold', alignment=TA_CENTER)),
    ]]
    
    ct = Table(cta_data, colWidths=[2.2*inch, 2.2*inch, 2.2*inch])
    ct.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,0), colors.HexColor('#0a2a0a')),
        ('BACKGROUND', (1,0), (1,0), colors.HexColor('#1a1a0a')),
        ('BACKGROUND', (2,0), (2,0), colors.HexColor('#2a1a0a')),
        ('GRID', (0,0), (-1,-1), 1, colors.HexColor('#333333')),
        ('TOPPADDING', (0,0), (-1,-1), 12),
        ('BOTTOMPADDING', (0,0), (-1,-1), 12),
        ('LINEABOVE', (0,0), (-1,0), 2, colors.HexColor('#f39c12')),
        ('LINEBELOW', (0,0), (-1,0), 2, colors.HexColor('#f39c12')),
    ]))
    s.append(ct)
    s.append(Spacer(1, 0.08*inch))

    s.append(Paragraph("Order karo: fiverr.com/s/8zLp", ParagraphStyle('order', fontSize=13, textColor=colors.HexColor('#f39c12'), alignment=TA_CENTER, fontName='Helvetica-Bold')))
    s.append(Paragraph("Questions? Telegram: @Ultron_Sprizen_bot | By Zaid Khan | SprizenTech", ParagraphStyle('foot', fontSize=9, textColor=colors.HexColor('#666666'), alignment=TA_CENTER)))

    doc.build(s)
    print("Menu Card PDF ready!")

make_menu()
