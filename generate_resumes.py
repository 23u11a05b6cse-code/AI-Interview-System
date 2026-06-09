import os
import random
from faker import Faker
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.units import inch

fake = Faker()

roles = [
    "Software Engineer",
    "Data Scientist",
    "Product Manager",
    "UX/UI Designer",
    "DevOps Engineer",
    "Marketing Manager",
    "Sales Executive",
    "Human Resources Manager",
    "Financial Analyst",
    "Operations Manager",
    "Content Writer",
    "Customer Success Manager",
    "Graphic Designer",
    "Network Engineer",
    "Business Analyst",
    "Quality Assurance Engineer",
    "Full Stack Developer",
    "Cloud Architect",
    "Cyber Security Analyst",
    "Project Manager"
]

output_dir = "sample resumes"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

def generate_resume(role, idx):
    name = fake.name()
    email = fake.email()
    phone = fake.phone_number()
    location = fake.city() + ", " + fake.state_abbr()
    
    filename = os.path.join(output_dir, f"{name.replace(' ', '_')}_{role.replace(' ', '_').replace('/', '_')}_Resume.pdf")
    
    doc = SimpleDocTemplate(filename, pagesize=letter,
                            rightMargin=inch, leftMargin=inch,
                            topMargin=inch, bottomMargin=inch)
    
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#2c3e50'),
        spaceAfter=12,
        alignment=1 # Center
    )
    
    subtitle_style = ParagraphStyle(
        'SubtitleStyle',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#34495e'),
        spaceAfter=12,
        alignment=1 # Center
    )
    
    heading_style = ParagraphStyle(
        'HeadingStyle',
        parent=styles['Heading3'],
        fontSize=14,
        textColor=colors.HexColor('#2980b9'),
        spaceAfter=6,
        spaceBefore=12,
        # ReportLab doesn't support border natively on ParagraphStyle as easily without custom flowables,
        # but we can simulate a line or just use color.
    )
    
    body_style = styles['Normal']
    
    bullet_style = ParagraphStyle(
        'BulletStyle',
        parent=styles['Normal'],
        leftIndent=20,
        spaceAfter=4,
        bulletIndent=10
    )
    
    Story = []
    
    # Header
    Story.append(Paragraph(name, title_style))
    Story.append(Paragraph(role, subtitle_style))
    contact_info = f"{phone}  |  {email}  |  {location}  |  linkedin.com/in/{name.replace(' ', '').lower()}"
    Story.append(Paragraph(contact_info, ParagraphStyle('ContactInfo', parent=styles['Normal'], alignment=1, textColor=colors.HexColor('#7f8c8d'), spaceAfter=20)))
    
    # Summary
    Story.append(Paragraph("Professional Summary", heading_style))
    summary_text = fake.paragraph(nb_sentences=4)
    Story.append(Paragraph(summary_text, body_style))
    Story.append(Spacer(1, 0.2 * inch))
    
    # Experience
    Story.append(Paragraph("Professional Experience", heading_style))
    
    for i in range(random.randint(2, 3)):
        company = fake.company()
        job_title = role if i == 0 else fake.job()
        
        start_year = int(fake.year())
        end_year = start_year + random.randint(1, 4)
        duration = f"{start_year} - {'Present' if i == 0 else end_year}"
        
        Story.append(Paragraph(f"<b>{job_title}</b> at {company}", body_style))
        Story.append(Paragraph(f"<i>{duration}</i>", ParagraphStyle('Duration', parent=styles['Normal'], textColor=colors.HexColor('#7f8c8d'), spaceAfter=4)))
        
        for _ in range(random.randint(3, 4)):
            Story.append(Paragraph(f"<bullet>&bull;</bullet> {fake.sentence(nb_words=10)}", bullet_style))
        Story.append(Spacer(1, 0.1 * inch))
        
    # Education
    Story.append(Paragraph("Education", heading_style))
    degree = random.choice(["Bachelor of Science", "Master of Science", "Bachelor of Arts", "MBA"])
    major = random.choice(["Computer Science", "Business Administration", "Information Technology", "Marketing", "Engineering"])
    Story.append(Paragraph(f"<b>{degree} in {major}</b>", body_style))
    Story.append(Paragraph(f"{fake.city()} University", body_style))
    Story.append(Paragraph(f"Graduated: {fake.year()}", ParagraphStyle('GradYear', parent=styles['Normal'], textColor=colors.HexColor('#7f8c8d'), spaceAfter=12)))
    
    # Skills
    Story.append(Paragraph("Skills", heading_style))
    
    # Predefined skills mapping
    tech_skills = {
        "Software Engineer": ["Python", "Java", "C++", "JavaScript", "React", "Node.js", "SQL", "Git", "Docker", "AWS", "Linux", "REST API"],
        "Data Scientist": ["Python", "R", "SQL", "Machine Learning", "TensorFlow", "PyTorch", "Pandas", "NLP", "Statistics", "Tableau", "Hadoop", "Spark"],
        "Product Manager": ["Agile", "Scrum", "Jira", "Roadmapping", "A/B Testing", "Data Analysis", "User Research", "SQL", "Strategy", "Communication", "Leadership", "Wireframing"],
        "UX/UI Designer": ["Figma", "Sketch", "Adobe XD", "Wireframing", "Prototyping", "User Research", "Usability Testing", "HTML", "CSS", "UI Design", "Interaction Design", "InVision"],
        "DevOps Engineer": ["AWS", "Azure", "Docker", "Kubernetes", "Jenkins", "CI/CD", "Terraform", "Ansible", "Linux", "Bash", "Python", "Git"],
        "Full Stack Developer": ["JavaScript", "React", "Node.js", "Express", "MongoDB", "SQL", "HTML/CSS", "Python", "Django", "Git", "Docker", "AWS"],
        "Business Analyst": ["SQL", "Excel", "Tableau", "Power BI", "Data Analysis", "Requirements Gathering", "Agile", "Jira", "Process Modeling", "Visio", "Communication", "Problem Solving"],
    }
    
    default_skills = ["Communication", "Problem Solving", "Project Management", "Team Leadership", "Data Analysis", "Microsoft Office", "Agile", "Time Management", "Customer Service", "Critical Thinking", "Adaptability", "Collaboration"]
    
    role_skills = tech_skills.get(role, default_skills)
    skills = random.sample(role_skills, min(12, len(role_skills)))
    
    # Group skills into rows of 3
    skills_table_data = [skills[i:i+3] for i in range(0, len(skills), 3)]
    
    t = Table(skills_table_data, colWidths=[2*inch, 2*inch, 2*inch])
    t.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TEXTCOLOR', (0,0), (-1,-1), colors.HexColor('#2c3e50')),
        ('FONTSIZE', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    Story.append(t)
    
    doc.build(Story)
    print(f"[{idx+1}/20] Generated resume for {role}: {filename}")

for idx, role in enumerate(roles):
    generate_resume(role, idx)

print("Finished generating 20 resumes in 'sample resumes' folder.")
