from reportlab.platypus import SimpleDocTemplate
from reportlab.platypus import Paragraph
from reportlab.platypus import Spacer
from reportlab.lib.styles import getSampleStyleSheet


def generate_report(output_path, ats_score, matched, missing):
    doc = SimpleDocTemplate(output_path)
    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph(f"ATS Score: {ats_score}%", styles['Heading1']))
    story.append(Spacer(1, 12))

    story.append(Paragraph("Matched Skills:", styles['Heading2']))
    story.append(Paragraph(', '.join(matched), styles['BodyText']))

    story.append(Spacer(1, 12))

    story.append(Paragraph("Missing Skills:", styles['Heading2']))
    story.append(Paragraph(', '.join(missing), styles['BodyText']))

    doc.build(story)
    