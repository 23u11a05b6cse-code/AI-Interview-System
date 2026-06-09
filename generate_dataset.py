import os
import pandas as pd
import random
from uuid import uuid4

# Create directory
os.makedirs('dataset', exist_ok=True)

roles = [
    {
        "role": "Frontend Developer",
        "description": "We are looking for a skilled Frontend Developer to build responsive user interfaces. You will work closely with the design team to implement UI/UX designs using React and standard web technologies.",
        "skills": "JavaScript, React, HTML, CSS, Redux, UI/UX, TypeScript, Webpack, Responsive Design, Next.js, Vue.js, SASS",
        "interview_tips": "1. Review React lifecycle methods and hooks.\\n2. Be prepared to build a small component from scratch.\\n3. Understand CSS Flexbox and Grid.\\n4. Explain how you handle state management."
    },
    {
        "role": "Backend Developer",
        "description": "Seeking a Backend Developer to build scalable server-side logic and APIs. You will design database schemas, implement authentication, and deploy on cloud infrastructure.",
        "skills": "Python, Django, Node.js, SQL, PostgreSQL, REST APIs, Docker, AWS, Microservices, Flask, Go, Java, Spring Boot",
        "interview_tips": "1. Prepare to design a scalable database schema.\\n2. Review RESTful API principles.\\n3. Be ready to discuss ORM vs raw SQL performance.\\n4. Understand containerization (Docker) basics."
    },
    {
        "role": "Data Scientist",
        "description": "Looking for a Data Scientist to analyze complex datasets and build predictive models. You will use machine learning techniques to drive business insights and optimize processes.",
        "skills": "Python, Machine Learning, Pandas, Scikit-Learn, SQL, Statistics, Data Visualization, TensorFlow, PyTorch, R, Tableau",
        "interview_tips": "1. Review fundamental statistical concepts.\\n2. Be ready to explain the difference between Random Forest and XGBoost.\\n3. Prepare a case study on how you handled missing data.\\n4. Brush up on SQL window functions."
    },
    {
        "role": "DevOps Engineer",
        "description": "We need a DevOps Engineer to manage our CI/CD pipelines and infrastructure. You will automate deployments, monitor system health, and ensure high availability.",
        "skills": "Linux, Docker, Kubernetes, Jenkins, CI/CD, AWS, Terraform, Bash, Monitoring, Ansible, Prometheus, Grafana",
        "interview_tips": "1. Explain your process for setting up a CI/CD pipeline.\\n2. Be prepared to write a simple shell script.\\n3. Discuss how you handle infrastructure as code (Terraform/Ansible).\\n4. Explain Kubernetes architecture."
    },
    {
        "role": "Full Stack Engineer",
        "description": "Join our fast-paced team as a Full Stack Engineer. You will work across the entire stack, building rich frontend experiences and robust backend APIs.",
        "skills": "JavaScript, React, Node.js, Express, MongoDB, SQL, AWS, Git, REST APIs, Python, Django, GraphQL",
        "interview_tips": "1. Be ready to explain the full request/response lifecycle.\\n2. Brush up on both React hooks and Express middleware.\\n3. Prepare to discuss how you structure a full-stack monorepo.\\n4. Review database indexing."
    },
    {
        "role": "Machine Learning Engineer",
        "description": "Seeking an ML Engineer to deploy scalable machine learning models into production. You will bridge the gap between data science and software engineering.",
        "skills": "Python, TensorFlow, PyTorch, Scikit-Learn, Docker, MLOps, AWS, NLP, Computer Vision, FastAPI, Kubernetes",
        "interview_tips": "1. Explain how you monitor models in production (model drift).\\n2. Discuss your experience with deploying models via REST APIs.\\n3. Review fundamental deep learning architectures.\\n4. Prepare to discuss MLOps best practices."
    },
    {
        "role": "Product Manager",
        "description": "We are looking for a highly analytical Product Manager to lead feature development. You will write PRDs, manage agile sprints, and coordinate between engineering and design.",
        "skills": "Agile, Scrum, Jira, PRD, Data Analysis, SQL, Stakeholder Management, A/B Testing, Strategy, Roadmap",
        "interview_tips": "1. Be prepared to discuss how you prioritize a backlog.\\n2. Explain a time you had to say 'no' to a stakeholder.\\n3. Review your knowledge of A/B testing methodology.\\n4. Practice a product design case study."
    },
    {
        "role": "UI/UX Designer",
        "description": "Join us as a UI/UX Designer to craft beautiful and intuitive digital experiences. You will conduct user research, create wireframes, and deliver high-fidelity prototypes.",
        "skills": "Figma, Adobe XD, Wireframing, Prototyping, User Research, Interaction Design, CSS, Sketch, InVision",
        "interview_tips": "1. Be ready to walk through your portfolio in detail.\\n2. Explain your process for conducting user research.\\n3. Discuss how you handle feedback from engineers.\\n4. Prepare for a whiteboarding design challenge."
    },
    {
        "role": "Mobile Developer",
        "description": "We are looking for a Mobile Developer to build native applications for iOS and Android platforms. You will optimize application performance and deliver high-quality mobile experiences.",
        "skills": "Swift, Kotlin, React Native, Flutter, iOS, Android, Mobile UI, Objective-C, Java, Dart, API Integration",
        "interview_tips": "1. Review state management in mobile frameworks.\\n2. Explain how to handle background tasks and memory management.\\n3. Prepare to discuss app store deployment processes.\\n4. Understand mobile UI/UX principles."
    },
    {
        "role": "QA Engineer",
        "description": "Seeking a Quality Assurance Engineer to ensure our software meets the highest standards. You will write automated test scripts, perform manual testing, and identify bugs before production release.",
        "skills": "Selenium, Cypress, Jest, PyTest, Automated Testing, Manual Testing, QA, Bug Tracking, Postman, API Testing",
        "interview_tips": "1. Explain the difference between Unit, Integration, and E2E testing.\\n2. Be ready to write a simple test script.\\n3. Discuss your strategy for regression testing.\\n4. Review how you track and document bugs."
    },
    {
        "role": "Cloud Architect",
        "description": "Looking for a Cloud Architect to design and oversee our cloud infrastructure. You will architect scalable, secure, and cost-effective cloud solutions.",
        "skills": "AWS, Azure, GCP, Cloud Security, System Design, Microservices, Serverless, Networking, IaaS, PaaS",
        "interview_tips": "1. Prepare to whiteboard a scalable cloud architecture.\\n2. Discuss strategies for cloud cost optimization.\\n3. Review identity and access management (IAM) best practices.\\n4. Explain disaster recovery planning."
    },
    {
        "role": "Data Analyst",
        "description": "Join our analytics team to transform raw data into actionable insights. You will build dashboards, write complex SQL queries, and present findings to stakeholders.",
        "skills": "SQL, Excel, Tableau, Power BI, Data Analysis, Python, Statistics, Dashboards, Data Cleaning",
        "interview_tips": "1. Be prepared for a live SQL test with complex joins and window functions.\\n2. Explain how you translate business questions into data requirements.\\n3. Discuss your experience with BI tools.\\n4. Review basic statistical concepts."
    },
    {
        "role": "Cybersecurity Analyst",
        "description": "We need a Cybersecurity Analyst to protect our infrastructure from threats. You will monitor security logs, perform vulnerability assessments, and respond to incidents.",
        "skills": "Cybersecurity, Network Security, Ethical Hacking, Firewalls, Penetration Testing, SIEM, Incident Response, Cryptography",
        "interview_tips": "1. Explain the OSI model and where firewalls operate.\\n2. Discuss how you would respond to a ransomware attack.\\n3. Review OWASP top 10 vulnerabilities.\\n4. Prepare to analyze a mock security log."
    },
    {
        "role": "System Administrator",
        "description": "Seeking a System Administrator to maintain our internal IT infrastructure. You will manage user accounts, configure servers, and ensure network uptime.",
        "skills": "Linux, Windows Server, Active Directory, Bash, Networking, Troubleshooting, VMware, DNS, DHCP",
        "interview_tips": "1. Discuss how you troubleshoot a server that is unreachable.\\n2. Review Active Directory and Group Policy basics.\\n3. Explain the DNS resolution process.\\n4. Prepare to write a bash script for basic server monitoring."
    },
    {
        "role": "Blockchain Developer",
        "description": "Looking for a Blockchain Developer to design and implement smart contracts and decentralized applications (dApps).",
        "skills": "Solidity, Ethereum, Blockchain, Web3.js, Smart Contracts, Rust, Go, Cryptography, Defi",
        "interview_tips": "1. Explain how a smart contract is deployed and executed.\\n2. Discuss security vulnerabilities in Solidity (e.g. Reentrancy).\\n3. Review consensus mechanisms (PoW vs PoS).\\n4. Prepare to write a simple ERC-20 contract."
    },
    {
        "role": "Game Developer",
        "description": "We are looking for a Game Developer to create immersive gaming experiences. You will write game logic, optimize graphics, and implement physics engines.",
        "skills": "Unity, Unreal Engine, C#, C++, 3D Modeling, Game Physics, Game Design, Rendering, Shaders",
        "interview_tips": "1. Be ready to explain the game loop and frame rendering.\\n2. Discuss object-oriented programming principles in C# or C++.\\n3. Review vector math and physics calculations.\\n4. Prepare to discuss memory management in game engines."
    },
    {
        "role": "Database Administrator",
        "description": "Seeking a DBA to manage our database clusters, ensure data integrity, and optimize query performance.",
        "skills": "MySQL, PostgreSQL, Oracle, MongoDB, SQL, Database Tuning, Backups, Replication, Sharding",
        "interview_tips": "1. Explain database replication and sharding strategies.\\n2. Discuss how you identify and optimize slow queries.\\n3. Review ACID properties and transaction isolation levels.\\n4. Prepare a disaster recovery plan for a database cluster."
    },
    {
        "role": "Network Engineer",
        "description": "Looking for a Network Engineer to design and maintain our corporate network infrastructure, ensuring high bandwidth and low latency.",
        "skills": "Networking, Cisco, Routers, Switches, TCP/IP, BGP, OSPF, VPN, Network Security, Wireshark",
        "interview_tips": "1. Explain the difference between TCP and UDP.\\n2. Discuss dynamic routing protocols like OSPF and BGP.\\n3. Review subnetting and VLAN configuration.\\n4. Prepare to troubleshoot a routing loop scenario."
    },
    {
        "role": "Embedded Systems Engineer",
        "description": "Join us to develop software for microcontrollers and IoT devices. You will write low-level code that interfaces directly with hardware.",
        "skills": "C, C++, Microcontrollers, IoT, RTOS, ARM, PCB Design, Hardware Integration, Assembly",
        "interview_tips": "1. Discuss the differences between an RTOS and a general-purpose OS.\\n2. Review bitwise operations in C.\\n3. Explain how interrupts work in a microcontroller.\\n4. Prepare to read and analyze a hardware datasheet."
    },
    {
        "role": "Business Analyst",
        "description": "We need a Business Analyst to bridge the gap between IT and the business. You will gather requirements, create process flowcharts, and facilitate project delivery.",
        "skills": "Business Analysis, Requirements Gathering, Agile, Visio, Stakeholder Management, Process Modeling, SQL",
        "interview_tips": "1. Explain your process for gathering requirements from difficult stakeholders.\\n2. Discuss the difference between functional and non-functional requirements.\\n3. Review UML and process flow diagrams.\\n4. Be prepared to translate a business problem into technical specs."
    }
]

print("Generating 100,000+ row dataset with expanded roles... This will take a few seconds.")

dataset = []
target_rows = 100000
rows_per_role = target_rows // len(roles)

for role in roles:
    base_skills = role["skills"].split(", ")
    for i in range(rows_per_role):
        variation = role.copy()
        
        # Select a random subset of skills to make each row unique
        num_skills = random.randint(3, len(base_skills))
        selected_skills = random.sample(base_skills, num_skills)
        variation["skills"] = ", ".join(selected_skills)
        
        # Add a unique identifier to the description to ensure diversity for the ML model
        variation["description"] = variation["description"] + f" [Req ID: {str(uuid4())[:8]}]"
        
        dataset.append(variation)

df = pd.DataFrame(dataset)
# Shuffle the dataset
df = df.sample(frac=1).reset_index(drop=True)

df.to_csv('dataset/job_dataset.csv', index=False)
print(f"Dataset generated successfully at dataset/job_dataset.csv with {len(df)} rows.")
