from django.core.management.base import BaseCommand
from drf_spectacular.generators import SchemaGenerator
import json
import os
from pathlib import Path


class Command(BaseCommand):
    help = 'Export OpenAPI schema to JSON file for version control and CI/CD'

    def add_arguments(self, parser):
        parser.add_argument(
            '--output',
            type=str,
            default='openapi.json',
            help='Output file path for OpenAPI schema (default: openapi.json)'
        )

    def handle(self, *args, **options):
        output_file = options['output']
        
        # Generate the schema
        generator = SchemaGenerator(patterns=None, urlconf=None)
        schema = generator.get_schema()
        
        # Ensure directory exists
        output_dir = os.path.dirname(output_file)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        # Write schema to file
        with open(output_file, 'w') as f:
            json.dump(schema, f, indent=2)
        
        self.stdout.write(
            self.style.SUCCESS(f'✓ OpenAPI schema exported to {output_file}')
        )
