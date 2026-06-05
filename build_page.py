def main():
    # 个⼈信息配置
    personal_info = {
        "name": "byl",
        "title": "AI Engineer",
        "description": "AI Engineer passionate about MLOps and automation.",
        "skills": ["Frontend","BackendEnd ","Python", "TensorFlow", "Git", "CI/CD", "Docker"],
        "projects": [
            {"name": "会议系统", "url": "https://github.com/lsy900916/meeting-system"},
             {"name": "homework", "url": "https://github.com/lsy900916/Xu-homework"},
             {"name": "homework2", "url": "https://github.com/lsy900916/Xu-homework2"},
             {"name": "homework3", "url": "https://github.com/lsy900916/Xu-homework3"}, 
             {"name": "homework4", "url": "https://github.com/lsy900916/Xu-homework4"},
            {"name": "个人页面", "url": "https://github.com/lsy900916/my-dev-card"}
        ],
        "contact": {
            "github": "https://github.com/lsy900916",
        }
    }
    # HTML模板
    html_content = f"""
    <!DOCTYPE html>
    <html lang="zh-CN">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{personal_info['name']} - Tech Card</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                max-width: 800px;
                margin: 0 auto;
                padding: 20px;
                line-height: 1.6;
                background-color: #f4f4f4;
            }}
            .container {{
                background: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 0 10px rgba(0,0,0,0.1);
            }}
            h1 {{
                color: #333;
                text-align: center;
                margin-bottom: 10px;
            }}
            .title {{
                text-align: center;
                color: #666;
                font-size: 1.2em;
                margin-bottom: 20px;
            }}
            .skills {{
                display: flex;
                flex-wrap: wrap;
                gap: 10px;
                margin: 20px 0;
            }}
            .skill {{
                background: #007bff;
                color: white;
                padding: 5px 15px;
                border-radius: 20px;
                font-size: 0.9em;
            }}
            .projects, .contact {{
                margin: 20px 0;
            }}
            a {{
                color: #007bff;
                text-decoration: none;
            }}
            a:hover {{
                text-decoration: underline;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>{personal_info['name']}</h1>
            <div class="title">{personal_info['title']}</div>
            <p>{personal_info['description']}</p>
            <h2>技能</h2>
            <div class="skills">
    """
    # 添加技能标签
    for skill in personal_info['skills']:
        html_content += f'                <span class="skill">{skill}</span>\n'
    html_content += """
            </div>
            <h2>项⽬经历</h2>
            <div class="projects">
                <ul>
    """
    # 添加项⽬链接
    for project in personal_info['projects']:
        html_content += f'                    <li><a href="{project["url"]}" target="_blank">{project["name"]}</a></li>\n'
    html_content += f"""
                </ul>
            </div>
            <h2>联系⽅式</h2>
            <div class="contact">
                <p>"""
    # 动态生成联系方式链接
    contact_links = []
    for platform, url in personal_info['contact'].items():
        contact_links.append(f'<a href="{url}" target="_blank">{platform.title()}</a>')
    html_content += " | ".join(contact_links)
    html_content += """
                </p>
            </div>
        </div>
    </body>
    </html>
    """
    # 写⼊⽂件
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    print("index.html generated successfully!")
if __name__ == "__main__":
    main()