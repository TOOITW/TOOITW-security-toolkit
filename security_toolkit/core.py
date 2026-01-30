"""
Security Toolkit - Core scanning functionality
"""
import subprocess
import json
import sys
from pathlib import Path
from typing import Dict, Tuple


class SecurityScanner:
    """Main security scanner class"""
    
    def __init__(self, project_path: str = "."):
        self.project_path = Path(project_path).absolute()
        self.reports_dir = self.project_path / "security-reports"
        self.reports_dir.mkdir(exist_ok=True)
    
    def check_tool_installed(self, tool_name: str) -> bool:
        """Check if a security tool is installed"""
        try:
            result = subprocess.run(
                [sys.executable, '-m', tool_name, '--version'],
                capture_output=True,
                timeout=5
            )
            return result.returncode == 0
        except:
            return False
    
    def install_tools(self) -> Dict[str, bool]:
        """Install required security tools"""
        tools = ['bandit', 'safety', 'pip-audit']
        results = {}
        
        print("📦 Installing security scanning tools...")
        for tool in tools:
            print(f"  Installing {tool}...")
            try:
                subprocess.run(
                    [sys.executable, '-m', 'pip', 'install', tool, '--quiet'],
                    check=True,
                    capture_output=True
                )
                results[tool] = True
            except:
                results[tool] = False
        
        return results
    
    def run_bandit(self) -> Tuple[int, int, int]:
        """Run Bandit SAST scan"""
        print("\n📝 Running Bandit (SAST)...")
        
        report_path = self.reports_dir / "bandit-report.json"
        
        try:
            subprocess.run(
                [sys.executable, '-m', 'bandit', '-r', str(self.project_path),
                 '-f', 'json', '-o', str(report_path),
                 '--exclude', './venv,./env,./.venv,./security-reports'],
                capture_output=True
            )
            
            with open(report_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                results = data.get('results', [])
                
                high = len([r for r in results if r['issue_severity'] == 'HIGH'])
                medium = len([r for r in results if r['issue_severity'] == 'MEDIUM'])
                low = len([r for r in results if r['issue_severity'] == 'LOW'])
                
                print(f"  🔴 HIGH: {high} | 🟡 MEDIUM: {medium} | 🟢 LOW: {low}")
                return high, medium, low
                
        except Exception as e:
            print(f"  ✗ Bandit scan failed: {e}")
            return 0, 0, 0
    
    def run_safety(self) -> int:
        """Run Safety dependency check"""
        print("\n🔍 Running Safety (SCA)...")
        
        report_path = self.reports_dir / "safety-report.json"
        
        try:
            result = subprocess.run(
                [sys.executable, '-m', 'safety', 'check', '--json'],
                capture_output=True,
                text=True
            )
            
            with open(report_path, 'w', encoding='utf-8') as f:
                f.write(result.stdout)
            
            if result.returncode == 0:
                print("  ✓ No vulnerabilities found")
                return 0
            else:
                try:
                    vulns = json.loads(result.stdout)
                    vuln_count = len(vulns)
                    print(f"  ⚠️  Found {vuln_count} vulnerabilities")
                    return vuln_count
                except:
                    return 0
                    
        except Exception as e:
            print(f"  ✗ Safety scan failed: {e}")
            return 0
    
    def run_pip_audit(self) -> int:
        """Run pip-audit"""
        print("\n🔎 Running pip-audit...")
        
        report_path = self.reports_dir / "pip-audit-report.json"
        
        try:
            result = subprocess.run(
                [sys.executable, '-m', 'pip_audit', '--format', 'json',
                 '--output', str(report_path)],
                capture_output=True
            )
            
            if result.returncode == 0:
                print("  ✓ No vulnerabilities found")
                return 0
            else:
                with open(report_path, 'r') as f:
                    data = json.load(f)
                    deps = data.get('dependencies', [])
                    vuln_count = sum(len(d.get('vulns', [])) for d in deps)
                    print(f"  ⚠️  Found {vuln_count} vulnerabilities")
                    return vuln_count
                    
        except Exception as e:
            print(f"  ✗ pip-audit scan failed: {e}")
            return 0
    
    def run_all(self) -> Dict:
        """Run all security scans"""
        print("🔒 Security Toolkit Scanner")
        print("=" * 60)
        print(f"Scanning: {self.project_path}")
        print("=" * 60)
        
        # Check tools
        if not self.check_tool_installed('bandit'):
            print("\n⚠️  Installing security tools...")
            self.install_tools()
        
        # Run scans
        high, medium, low = self.run_bandit()
        safety_vulns = self.run_safety()
        audit_vulns = self.run_pip_audit()
        
        # Summary
        print("\n" + "=" * 60)
        print("📋 Scan Complete!")
        print("=" * 60)
        
        total = high + safety_vulns + audit_vulns
        
        if total == 0:
            print("\n🎉 No critical issues found!")
        else:
            print(f"\n⚠️  Found {total} critical issues")
        
        print(f"\n📊 Reports: {self.reports_dir}")
        
        return {
            'bandit': {'high': high, 'medium': medium, 'low': low},
            'safety': {'vulnerabilities': safety_vulns},
            'pip_audit': {'vulnerabilities': audit_vulns}
        }


def scan_project(project_path: str = ".") -> Dict:
    """Convenience function to scan a project"""
    scanner = SecurityScanner(project_path)
    return scanner.run_all()
