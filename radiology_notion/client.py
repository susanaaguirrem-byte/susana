import os
from typing import Optional
from notion_client import Client
from .models import CasoRadiologia


class RadiologyNotionClient:
    def __init__(self, api_key: Optional[str] = None, database_id: Optional[str] = None):
        self.client = Client(auth=api_key or os.environ["NOTION_API_KEY"])
        self.database_id = database_id or os.environ["NOTION_DATABASE_ID"]

    def agregar_caso(self, caso: CasoRadiologia) -> dict:
        response = self.client.pages.create(
            parent={"database_id": self.database_id},
            properties=caso.to_notion_properties(),
        )
        return response

    def listar_casos(self, modalidad: Optional[str] = None) -> list[CasoRadiologia]:
        filters = []
        if modalidad:
            filters.append({
                "property": "Modalidad",
                "rich_text": {"contains": modalidad},
            })

        query_args: dict = {"database_id": self.database_id}
        if filters:
            query_args["filter"] = {"and": filters} if len(filters) > 1 else filters[0]

        results = []
        while True:
            response = self.client.databases.query(**query_args)
            for page in response.get("results", []):
                results.append(CasoRadiologia.from_notion_page(page))
            if not response.get("has_more"):
                break
            query_args["start_cursor"] = response["next_cursor"]

        return results

    def buscar_casos(self, termino: str) -> list[CasoRadiologia]:
        response = self.client.databases.query(
            database_id=self.database_id,
            filter={
                "or": [
                    {"property": "Caso", "title": {"contains": termino}},
                    {"property": "hallazgos", "rich_text": {"contains": termino}},
                    {"property": "diferenciales", "rich_text": {"contains": termino}},
                ]
            },
        )
        return [CasoRadiologia.from_notion_page(p) for p in response.get("results", [])]
