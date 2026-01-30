"""
Security Toolkit - Command Line Interface
"""
import sys
import argparse
from pathlib import Path
from . import __version__
from .core import scan_project


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description='Security Toolkit - Python Security Scanner',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  security-scan run                  # Scan current directory
  security-scan run /path/to/project # Scan specific project
  security-scan --version            # Show version
  
For more information, visit: https://github.com/yourusername/security-toolkit
        """
    )
    
    parser.add_argument(
        '--version',
        action='version',
        version=f'security-toolkit {__version__}'
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Run command
    run_parser = subparsers.add_parser(
        'run',
        help='Run security scans'
    )
    run_parser.add_argument(
        'project_path',
        nargs='?',
        default='.',
        help='Path to project (default: current directory)'
    )
    
    args = parser.parse_args()
    
    if args.command == 'run':
        print(f"🔒 Security Toolkit v{__version__}")
        print()
        
        project_path = args.project_path
        
        if not Path(project_path).exists():
            print(f"❌ Error: Path does not exist: {project_path}")
            sys.exit(1)
        
        # Run scan
        results = scan_project(project_path)
        
        # Exit code based on results
        critical_issues = (
            results['bandit']['high'] +
            results['safety']['vulnerabilities'] +
            results['pip_audit']['vulnerabilities']
        )
        
        sys.exit(1 if critical_issues > 0 else 0)
    
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
