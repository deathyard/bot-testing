from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, black
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT

OUTPUT_PATH = "Resume-Feb-2026.pdf"

MARGIN = 0.45 * inch
PAGE_W, PAGE_H = letter

DARK = HexColor("#1a1a1a")
ACCENT = HexColor("#2b5797")
GRAY = HexColor("#444444")
RULE_COLOR = HexColor("#2b5797")

name_style = ParagraphStyle(
    "Name", fontName="Helvetica-Bold", fontSize=16,
    leading=19, textColor=DARK, alignment=TA_CENTER,
)
contact_style = ParagraphStyle(
    "Contact", fontName="Helvetica", fontSize=9,
    leading=11, textColor=GRAY, alignment=TA_CENTER,
)
section_style = ParagraphStyle(
    "Section", fontName="Helvetica-Bold", fontSize=11,
    leading=13, textColor=ACCENT, spaceBefore=6, spaceAfter=2,
)
company_style = ParagraphStyle(
    "Company", fontName="Helvetica-Bold", fontSize=9.5,
    leading=12, textColor=DARK,
)
role_date_style = ParagraphStyle(
    "RoleDate", fontName="Helvetica-Oblique", fontSize=9,
    leading=11, textColor=GRAY,
)
bullet_style = ParagraphStyle(
    "Bullet", fontName="Helvetica", fontSize=9,
    leading=11.5, textColor=DARK, leftIndent=14, bulletIndent=4,
    spaceBefore=1, spaceAfter=1,
)
summary_style = ParagraphStyle(
    "Summary", fontName="Helvetica", fontSize=9,
    leading=12, textColor=DARK,
)
project_title_style = ParagraphStyle(
    "ProjectTitle", fontName="Helvetica-Bold", fontSize=9.5,
    leading=12, textColor=DARK,
)
edu_style = ParagraphStyle(
    "Edu", fontName="Helvetica", fontSize=9.5,
    leading=12, textColor=DARK,
)

def section_header(text):
    return [
        Paragraph(text, section_style),
        HRFlowable(width="100%", thickness=0.8, color=RULE_COLOR,
                    spaceBefore=0, spaceAfter=4),
    ]

def job_block(company, location, role, dates, bullets):
    col_w = PAGE_W - 2 * MARGIN
    left = Paragraph(f"<b>{company}</b>, {location}", company_style)
    right = Paragraph(dates, ParagraphStyle(
        "RD", parent=role_date_style, alignment=TA_RIGHT))
    tbl = Table([[left, right]], colWidths=[col_w * 0.65, col_w * 0.35])
    tbl.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    items = [tbl, Paragraph(role, role_date_style)]
    for b in bullets:
        items.append(Paragraph(f"\u2022  {b}", bullet_style))
    return items

def project_block(title, bullets):
    items = [Paragraph(title, project_title_style)]
    for b in bullets:
        items.append(Paragraph(f"\u2022  {b}", bullet_style))
    return items


def build():
    doc = SimpleDocTemplate(
        OUTPUT_PATH, pagesize=letter,
        leftMargin=MARGIN, rightMargin=MARGIN,
        topMargin=MARGIN, bottomMargin=MARGIN,
    )

    story = []

    # --- Header ---
    story.append(Paragraph("SAUMYA DOOGAR", name_style))
    story.append(Spacer(1, 2))
    story.append(Paragraph(
        "saumya.doogar47@gmail.com  |  +91 9869972094  |  Bangalore, India",
        contact_style))
    story.append(Spacer(1, 4))

    # --- Skills ---
    story.extend(section_header("SKILLS"))
    story.append(Paragraph(
        "<b>Languages &amp; Frameworks:</b> Python, HTML, CSS, FastAPI, Django, Spark, Kafka<br/>"
        "<b>DevOps &amp; Infrastructure:</b> Docker, Kubernetes, Jenkins, ArgoCD, Helm, Ansible, Vault<br/>"
        "<b>CI/CD &amp; Platforms:</b> GitHub Actions, GitLab CI/CD, Linux, MCP",
        summary_style))

    # --- Experience ---
    story.extend(section_header("EXPERIENCE"))

    story.extend(job_block(
        "Nutanix", "Bangalore", "MTS-2 DevOps", "Jul 2024 \u2013 Present", [
            "Manage end-to-end CI/CD on Jenkins hosted on Kubernetes with Ansible and Vault for IaC and secret management.",
            "Created and managed Nutanix Kubernetes Platform (NKP) clusters on data-center hardware with NVIDIA GPU compatibility.",
            "Developed an MCP server with multiple clients to streamline daily operational workflows.",
            "Created and maintained self-managed Kubernetes clusters using kubeadm and kops.",
            "Led migration of CI/CD flows from GitLab\u2019s managed solution to internally hosted Vault, Ansible, and Jenkins.",
            "Authored automation to deploy Nutanix Kubernetes Platform on an internal infrastructure provisioning portal.",
        ]))
    story.append(Spacer(1, 3))

    story.extend(job_block(
        "Groww", "Bangalore", "SDE-1 DevOps", "Jan 2022 \u2013 Jul 2024", [
            "Introduced Kafka on Kubernetes for all current and future components; implemented monitoring, operations, authentication, and maintenance.",
            "Achieved zero-downtime maintenance and updates on Kafka, including production rebalances.",
            "Built a custom Python library enabling developers to manage Kafka clusters/topics, MirrorMaker2, and Cruise Control with minimal effort.",
            "Set up CDC (Change Data Capture) flow for the data-platform team via Kafka Connect with full observability.",
            "Used Crossplane to manage non-Kubernetes infrastructure components through Kubernetes CRDs.",
        ]))
    story.append(Spacer(1, 3))

    story.extend(job_block(
        "OLA Cabs", "Bangalore", "SDE Platform Intern", "Jun 2021 \u2013 Dec 2022", [
            "Built a Python CLI tool to bootstrap folder structures for Apache Airflow DAG development.",
            "Created a client library providing a SparkContext builder base class for developer use.",
        ]))

    # --- Projects ---
    story.extend(section_header("PROJECTS"))

    story.extend(project_block("AutoKafka", [
        "Python library automating Kafka day-to-day operations, cluster deployment on Kubernetes/VM, and MirrorMaker2 with full observability.",
        "Uses kafka-python, Kubernetes Python client, and GitHub Actions for GKE deployments.",
    ]))
    story.append(Spacer(1, 2))

    story.extend(project_block("Svc-Debugger", [
        "Enables development teams to capture on-demand thread dumps of Java services for debugging; integrated with Grafana\u2019s observability stack.",
    ]))
    story.append(Spacer(1, 2))

    story.extend(project_block("DevopsIQ", [
        "Suite of MCP servers (Jenkins, Kubernetes, Kafka, Vault) unified through a single interactive Slack chat-bot client.",
    ]))
    story.append(Spacer(1, 2))

    story.extend(project_block("Alert Subscription Dashboard", [
        "UI-driven tool for developers to create and manage alerts to Slack and PagerDuty; supports Kafka consumer-lag alerts via Burrow.",
    ]))

    # --- Education ---
    story.extend(section_header("EDUCATION"))
    col_w = PAGE_W - 2 * MARGIN
    edu_left = Paragraph(
        "<b>Indian Institute of Information Technology, Sri City</b><br/>"
        "Bachelor of Technology in Computer Science Engineering (8.1 GPA)",
        edu_style)
    edu_right = Paragraph(
        "Aug 2018 \u2013 May 2022",
        ParagraphStyle("EduR", parent=edu_style, alignment=TA_RIGHT))
    tbl = Table([[edu_left, edu_right]], colWidths=[col_w * 0.7, col_w * 0.3])
    tbl.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    story.append(tbl)

    doc.build(story)
    print(f"Generated {OUTPUT_PATH}")


if __name__ == "__main__":
    build()
