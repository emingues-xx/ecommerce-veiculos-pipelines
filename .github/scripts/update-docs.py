#!/usr/bin/env python3
"""
Script to update documentation using Claude API based on component changes.
"""

import argparse
import json
import os
import re
from pathlib import Path
from typing import Dict, Any, List
import anthropic

def load_changes_analysis(changes_file: str) -> Dict[str, Any]:
    """Load the changes analysis from JSON file."""
    with open(changes_file, 'r') as f:
        return json.load(f)

def load_prompt_template() -> str:
    """Load the prompt template."""
    template_path = Path(__file__).parent / "prompt-template.md"
    with open(template_path, 'r') as f:
        return f.read()

def get_related_components(component: str) -> List[str]:
    """Get list of related components based on system."""
    component_systems = {
        "vitrine-veiculos-web": ["vitrine-veiculos-api", "vitrine-veiculos-bff"],
        "vitrine-veiculos-api": ["vitrine-veiculos-web", "vitrine-veiculos-bff"],
        "vitrine-veiculos-bff": ["vitrine-veiculos-web", "vitrine-veiculos-api"],
        "backoffice-veiculos-web": ["backoffice-veiculos-api", "backoffice-veiculos-bff"],
        "backoffice-veiculos-api": ["backoffice-veiculos-web", "backoffice-veiculos-bff"],
        "backoffice-veiculos-bff": ["backoffice-veiculos-web", "backoffice-veiculos-api"],
        "ecommerce-veiculos-shared": ["vitrine-veiculos-web", "vitrine-veiculos-api", "backoffice-veiculos-web", "backoffice-veiculos-api"],
        "ecommerce-veiculos-ui-components": ["vitrine-veiculos-web", "backoffice-veiculos-web"],
        "ecommerce-veiculos-pipelines": ["all components"]
    }
    
    return component_systems.get(component, [])

def format_prompt(template: str, analysis: Dict[str, Any]) -> str:
    """Format the prompt template with analysis data."""
    
    # Format change types as bullet list
    change_types_list = "\n".join([f"- {change}" for change in analysis["change_types"]])
    
    # Format architectural changes
    arch_changes = "\n".join([f"- {change}" for change in analysis["architectural_changes"]])
    if not arch_changes:
        arch_changes = "- Nenhuma mudança arquitetural detectada"
    
    # Format recent commits
    recent_commits = "\n".join([f"- {commit}" for commit in analysis["git_changes"].get("recent_commits", [])])
    if not recent_commits:
        recent_commits = "- Nenhum commit recente encontrado"
    
    # Get related components
    related_components = get_related_components(analysis["component"])
    related_list = ", ".join(related_components) if related_components else "Nenhum"
    
    # Format dependencies changed
    deps_changed = "Não detectado"
    if analysis["package_info"].get("dependencies"):
        deps_changed = ", ".join(analysis["package_info"]["dependencies"][:10])  # Limit to first 10
    
    # Fill template
    formatted_prompt = template.format(
        component_name=analysis["component"],
        pr_title=analysis["pr_title"],
        pr_description=analysis["pr_body"][:500] + "..." if len(analysis["pr_body"]) > 500 else analysis["pr_body"],
        change_types_list=change_types_list,
        package_version=analysis["package_info"].get("version", "Não detectado"),
        dependencies_changed=deps_changed,
        available_scripts=", ".join(analysis["package_info"].get("scripts", [])),
        architectural_changes=arch_changes,
        recent_commits=recent_commits,
        files_changed=analysis["git_changes"].get("files_changed", "Não detectado"),
        related_components=related_list
    )
    
    return formatted_prompt

def call_claude_api(prompt: str, api_key: str) -> str:
    """Call Claude API to generate documentation updates."""
    client = anthropic.Anthropic(api_key=api_key)
    
    try:
        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=8000,
            temperature=0.1,
            system="You are Claude Code, a documentation expert specializing in technical documentation for software projects. You analyze code changes and update documentation accurately, maintaining consistency and quality. Always provide specific, actionable updates based on the detected changes.",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )
        
        return message.content[0].text
        
    except Exception as e:
        print(f"Error calling Claude API: {e}")
        return ""

def parse_claude_response(response: str) -> Dict[str, Any]:
    """Parse Claude's response to extract file updates."""
    updates = {
        "files_to_update": [],
        "new_files": [],
        "summary": ""
    }
    
    # Simple parsing - in production, you might want more sophisticated parsing
    # Look for file paths and content sections
    lines = response.split('\n')
    current_file = None
    current_content = []
    
    for line in lines:
        # Detect file path patterns
        if re.match(r'.*docs/.*\.md', line) or line.startswith('# ') and '.md' in line:
            if current_file and current_content:
                updates["files_to_update"].append({
                    "path": current_file,
                    "content": "\n".join(current_content)
                })
            current_file = line.strip()
            current_content = []
        elif current_file:
            current_content.append(line)
    
    # Add last file if exists
    if current_file and current_content:
        updates["files_to_update"].append({
            "path": current_file,
            "content": "\n".join(current_content)
        })
    
    # Extract summary from response
    summary_start = response.find("## Resumo") or response.find("## Summary")
    if summary_start > -1:
        updates["summary"] = response[summary_start:summary_start+500]
    
    return updates

def apply_documentation_updates(updates: Dict[str, Any], catalog_path: str):
    """Apply the documentation updates to actual files."""
    base_path = Path(catalog_path)
    
    for file_update in updates["files_to_update"]:
        file_path = file_update["path"]
        content = file_update["content"]
        
        # Clean up file path
        if file_path.startswith("docs/"):
            full_path = base_path / file_path
        else:
            # Try to extract path from text
            path_match = re.search(r'docs/[^\s]+\.md', file_path)
            if path_match:
                full_path = base_path / path_match.group()
            else:
                print(f"Could not determine file path for: {file_path}")
                continue
        
        # Ensure directory exists
        full_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Write content to file
        try:
            with open(full_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✅ Updated: {full_path}")
        except Exception as e:
            print(f"❌ Error updating {full_path}: {e}")

def main():
    parser = argparse.ArgumentParser(description='Update documentation using Claude API')
    parser.add_argument('--component', required=True, help='Component name')
    parser.add_argument('--changes-file', required=True, help='Path to changes analysis JSON')
    parser.add_argument('--catalog-path', required=True, help='Path to catalog repository')
    
    args = parser.parse_args()
    
    # Get API key from environment
    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        print("❌ ANTHROPIC_API_KEY environment variable not set")
        return 1
    
    # Load data
    analysis = load_changes_analysis(args.changes_file)
    template = load_prompt_template()
    
    # Format prompt
    prompt = format_prompt(template, analysis)
    
    print(f"🤖 Calling Claude API for component: {args.component}")
    
    # Call Claude API
    response = call_claude_api(prompt, api_key)
    
    if not response:
        print("❌ Failed to get response from Claude API")
        return 1
    
    print("✅ Received response from Claude API")
    
    # Parse response and apply updates
    updates = parse_claude_response(response)
    apply_documentation_updates(updates, args.catalog_path)
    
    print(f"📚 Documentation update complete for {args.component}")
    
    # Save full response for debugging
    with open('claude-response.md', 'w') as f:
        f.write(response)
    
    return 0

if __name__ == "__main__":
    exit(main())