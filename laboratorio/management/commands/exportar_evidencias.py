import json
from pathlib import Path

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError

from laboratorio.evidence_export import export_document


class Command(BaseCommand):
    help = "Exporta, somente para leitura, as evidencias locais (IDs, datas, Gate, cobertura) para a entrega."

    def add_arguments(self, parser):
        parser.add_argument("--saida", default="entrega/evidencias/evidencias.json")
        parser.add_argument("--usuario", default="aluno")

    def handle(self, *args, **options):
        user = get_user_model().objects.filter(username=options["usuario"]).first()
        if user is None:
            raise CommandError("Usuario nao encontrado. Execute a preparacao antes.")
        target = Path(options["saida"])
        if not target.is_absolute():
            target = Path(settings.BASE_DIR) / target
        target.parent.mkdir(parents=True, exist_ok=True)
        document = export_document(user)
        target.write_text(json.dumps(document, ensure_ascii=False, indent=2), encoding="utf-8")
        self.stdout.write(self.style.SUCCESS(f"Evidencias exportadas em {target}"))
        self.stdout.write(f"Impressao digital (sha256): {document['sha256']}")
