#!/usr/bin/env python3
"""
Script to analyze code changes in a component repository and generate
change summary for documentation updates.
"""

import argparse
import json
import os
import subprocess
import re
from pathlib import Path
from typing import Dict, List, Any

def run_command(cmd: List[str], cwd: str = None) -> str:
    """Execute a command and return stdout."""
    try:
        result = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, check=True)
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"Command failed: {' '.join(cmd)}")
        print(f"Error: {e.stderr}")
        return ""

def detect_change_types(repo_path: str, pr_title: str, pr_body: str) -> List[str]:
    """Detect types of changes based on git diff and PR information."""
    change_types = []
    
    # Analyze PR title for conventional commit patterns
    if re.search(r'\bfeat(\(|\:)', pr_title.lower()):
        change_types.append("Nova feature implementada")
    elif re.search(r'\bfix(\(|\:)', pr_title.lower()):
        change_types.append("Correção de bugs")
    elif re.search(r'\brefactor(\(|\:)', pr_title.lower()):
        change_types.append("Refatoração de código")
    elif re.search(r'\bperf(\(|\:)', pr_title.lower()):
        change_types.append("Melhoria de performance")
    
    # Analyze changed files
    try:
        os.chdir(repo_path)
        
        # Get list of changed files from recent commits
        changed_files = run_command(['git', 'diff', '--name-only', 'HEAD~5..HEAD'])
        
        if not changed_files:
            # Fallback: get all files changed in last commit
            changed_files = run_command(['git', 'diff', '--name-only', 'HEAD~1..HEAD'])
        
        files = changed_files.split('\n') if changed_files else []
        
        # Analyze file patterns
        for file in files:
            if not file:
                continue
                
            if file.endswith(('.ts', '.js', '.tsx', '.jsx')):
                if 'api' in file.lower() or 'route' in file.lower():
                    change_types.append("Alteração de API/endpoints")
                elif 'component' in file.lower():
                    change_types.append("Alteração de componentes")
                elif 'config' in file.lower() or 'env' in file.lower():
                    change_types.append("Alteração de configuração")
                    
            elif file.endswith('.json') and 'package' in file:
                change_types.append("Mudança de dependências")
                
            elif file.endswith(('.md', '.yml', '.yaml')) and 'docker' in file.lower():
                change_types.append("Mudança de arquitetura")
                
            elif 'test' in file.lower() or 'spec' in file.lower():
                change_types.append("Alteração de testes")
                
    except Exception as e:
        print(f"Error analyzing files: {e}")
    
    # Remove duplicates and return
    return list(set(change_types)) if change_types else ["Alteração geral de código"]

def extract_package_info(repo_path: str) -> Dict[str, Any]:
    """Extract package.json information."""
    package_json_path = Path(repo_path) / "package.json"
    
    if package_json_path.exists():
        try:
            with open(package_json_path, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error reading package.json: {e}")
    
    return {}

def analyze_git_changes(repo_path: str) -> Dict[str, Any]:
    """Analyze git changes to understand what was modified."""
    try:
        os.chdir(repo_path)
        
        # Get recent commits
        commits = run_command(['git', 'log', '--oneline', '-5'])
        
        # Get file statistics
        files_changed = run_command(['git', 'diff', '--stat', 'HEAD~5..HEAD'])
        
        # Get detailed diff for analysis
        diff_summary = run_command(['git', 'diff', '--stat', '--summary', 'HEAD~1..HEAD'])
        
        return {
            "recent_commits": commits.split('\n') if commits else [],
            "files_changed": files_changed,
            "diff_summary": diff_summary
        }
        
    except Exception as e:
        print(f"Error analyzing git changes: {e}")
        return {}

def detect_architectural_changes(repo_path: str) -> List[str]:
    """Detect architectural changes by analyzing specific files."""
    arch_changes = []
    
    try:
        os.chdir(repo_path)
        
        # Check for changes in architecture-related files
        arch_files = [
            'src/config/',
            'src/lib/',
            'src/utils/',
            'dockerfile',
            'docker-compose.yml',
            'next.config.js',
            'vite.config.ts',
            'webpack.config.js'
        ]
        
        for file_pattern in arch_files:
            changed = run_command(['git', 'diff', '--name-only', 'HEAD~5..HEAD', file_pattern])
            if changed:
                arch_changes.append(f"Changes detected in {file_pattern}")
                
    except Exception as e:
        print(f"Error detecting architectural changes: {e}")
    
    return arch_changes

def main():
    parser = argparse.ArgumentParser(description='Analyze component changes')
    parser.add_argument('--component', required=True, help='Component name')
    parser.add_argument('--repo-path', required=True, help='Path to component repository')
    parser.add_argument('--pr-title', required=True, help='PR title')
    parser.add_argument('--pr-body', default='', help='PR body')
    
    args = parser.parse_args()
    
    # Analyze changes
    change_types = detect_change_types(args.repo_path, args.pr_title, args.pr_body)
    package_info = extract_package_info(args.repo_path)
    git_changes = analyze_git_changes(args.repo_path)
    arch_changes = detect_architectural_changes(args.repo_path)
    
    # Generate analysis summary
    analysis = {
        "component": args.component,
        "pr_title": args.pr_title,
        "pr_body": args.pr_body,
        "change_types": change_types,
        "package_info": {
            "name": package_info.get("name", ""),
            "version": package_info.get("version", ""),
            "dependencies": list(package_info.get("dependencies", {}).keys()),
            "scripts": list(package_info.get("scripts", {}).keys())
        },
        "git_changes": git_changes,
        "architectural_changes": arch_changes,
        "analysis_timestamp": subprocess.run(['date', '-u'], capture_output=True, text=True).stdout.strip()
    }
    
    # Save analysis to file
    with open('changes-analysis.json', 'w') as f:
        json.dump(analysis, f, indent=2)
    
    print(f"✅ Analysis complete for component: {args.component}")
    print(f"📊 Change types detected: {', '.join(change_types)}")
    print(f"🏗️ Architectural changes: {len(arch_changes)} detected")
    
if __name__ == "__main__":
    main()