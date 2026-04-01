from jinja2 import Environment, FileSystemLoader
import os

async def generate_template(template_path: str, context: dict) -> str:
    
    templates_dir = os.path.join(os.path.dirname(__file__), "templates")
    env = Environment(loader=FileSystemLoader(templates_dir))
    template = env.get_template(template_path)
    return template.render(**context)