"""
Demo Script - Demonstrates the Legacy Code Modernization Tool
This script runs the modernization process programmatically
"""

import os
import sys

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from modernizer.analyzer import LegacyCodeAnalyzer
from modernizer.refactorer import CodeRefactorer
from modernizer.test_generator import TestGenerator
from modernizer.doc_generator import DocumentationGenerator


def main():
    """Run the modernization demo"""
    
    print("=" * 70)
    print("🚀 Legacy Code Modernization Tool - DEMO")
    print("=" * 70)
    
    # Configuration
    input_dir = "./legacy_code"
    output_dir = "./output"
    
    # Step 1: Analyze legacy code
    print("\n📊 Step 1: Analyzing legacy code...")
    print("-" * 70)
    
    analyzer = LegacyCodeAnalyzer()
    analysis_result = analyzer.analyze_directory(input_dir)
    
    print(f"✅ Analysis complete!")
    print(f"   • Found {len(analysis_result.modules)} modules:")
    for module_name, module in analysis_result.modules.items():
        print(f"     - {module_name}: {len(module.functions)} functions")
    print(f"   • Global state variables: {len(analysis_result.global_state)}")
    print(f"   • Database operations: {len(analysis_result.database_operations)}")
    print(f"   • Issues found: {len(analysis_result.issues)}")
    
    # Step 2: Generate modernization roadmap
    print("\n🗺️  Step 2: Generating modernization roadmap...")
    print("-" * 70)
    
    roadmap = analyzer.generate_modernization_roadmap()
    print(f"✅ Roadmap created with {len(roadmap)} steps:")
    for step in roadmap[:3]:  # Show first 3 steps
        print(f"   {step['step']}. {step['title']} (Priority: {step['priority']})")
    print(f"   ... and {len(roadmap) - 3} more steps")
    
    # Step 3: Generate dependency map
    print("\n🔗 Step 3: Mapping dependencies...")
    print("-" * 70)
    
    dependencies = analyzer.identify_dependencies()
    print(f"✅ Mapped {len(dependencies)} service dependencies:")
    for service, deps in dependencies.items():
        if deps:
            print(f"   • {service} → {', '.join(deps)}")
    
    # Step 4: Refactor code into microservices
    print("\n🔧 Step 4: Refactoring code into microservices...")
    print("-" * 70)
    
    refactorer = CodeRefactorer(analysis_result)
    refactorer.output_dir = output_dir
    refactorer.generate_microservices()
    
    print("✅ Microservices generated:")
    print("   • Shared database models")
    for module_name in analysis_result.modules.keys():
        print(f"   • {module_name}")
    print("   • API Gateway")
    
    # Step 5: Generate tests
    print("\n🧪 Step 5: Generating unit tests...")
    print("-" * 70)
    
    test_generator = TestGenerator(output_dir)
    test_generator.generate_all_tests()
    test_generator.generate_pytest_config()
    
    print("✅ Unit tests generated:")
    print("   • User Service tests")
    print("   • Product Service tests")
    print("   • Order Service tests")
    print("   • Payment Service tests")
    print("   • Pytest configuration")
    
    # Step 6: Generate documentation
    print("\n📚 Step 6: Generating documentation...")
    print("-" * 70)
    
    doc_generator = DocumentationGenerator(analysis_result, output_dir)
    doc_generator.generate_all_docs()
    
    print("✅ Documentation generated:")
    print("   • README.md - Complete setup guide")
    print("   • modernization_roadmap.md - Transformation plan")
    print("   • dependency_map.md - Service dependencies")
    print("   • architecture.md - Architecture details")
    print("   • api_documentation.md - API reference")
    
    # Summary
    print("\n" + "=" * 70)
    print("✨ MODERNIZATION COMPLETE!")
    print("=" * 70)
    
    print(f"\n📁 Output Location: {output_dir}/")
    print("\n📋 Generated Structure:")
    print("   output/")
    print("   ├── services/")
    print("   │   ├── shared/models.py")
    print("   │   ├── userservice/")
    print("   │   ├── productservice/")
    print("   │   ├── orderservice/")
    print("   │   ├── paymentservice/")
    print("   │   └── reportingservice/")
    print("   ├── api/")
    print("   │   └── gateway.py")
    print("   └── docs/")
    print("       ├── README.md")
    print("       ├── modernization_roadmap.md")
    print("       ├── dependency_map.md")
    print("       ├── architecture.md")
    print("       └── api_documentation.md")
    
    print("\n💡 Next Steps:")
    print("   1. Review generated code in output/ directory")
    print("   2. Read output/README.md for setup instructions")
    print("   3. Install dependencies: pip install -r requirements.txt")
    print("   4. Run services individually or via API Gateway")
    
    print("\n🎯 Key Improvements:")
    print("   ✅ Monolith → 5 independent microservices")
    print("   ✅ Global state → Dependency injection")
    print("   ✅ MD5 hashing → Bcrypt security")
    print("   ✅ No tests → Comprehensive test suite")
    print("   ✅ No docs → Full documentation")
    print("   ✅ Tight coupling → Loose coupling")
    
    print("\n🎉 Demo Complete! Happy coding!")
    print("=" * 70)


if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

# Made with Bob
