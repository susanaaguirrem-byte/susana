from dataclasses import dataclass, field
from datetime import date
from typing import Optional


@dataclass
class CasoRadiologia:
    caso: str
    modalidad: str
    hallazgos: str
    diferenciales: str
    fecha: Optional[date] = None
    edad: Optional[float] = None
    que_buscar: Optional[str] = None
    red_flags: Optional[str] = None
    soporte: Optional[str] = None

    def to_notion_properties(self) -> dict:
        props = {
            "Caso": {"title": [{"text": {"content": self.caso}}]},
            "Modalidad": {"rich_text": [{"text": {"content": self.modalidad}}]},
            "hallazgos": {"rich_text": [{"text": {"content": self.hallazgos}}]},
            "diferenciales": {"rich_text": [{"text": {"content": self.diferenciales}}]},
        }
        if self.fecha:
            props["FECHA"] = {"date": {"start": self.fecha.isoformat()}}
        if self.edad is not None:
            props["edad"] = {"number": self.edad}
        if self.que_buscar:
            props["que_buscar"] = {"rich_text": [{"text": {"content": self.que_buscar}}]}
        if self.red_flags:
            props["red_flags"] = {"rich_text": [{"text": {"content": self.red_flags}}]}
        if self.soporte:
            props["soporte"] = {"rich_text": [{"text": {"content": self.soporte}}]}
        return props

    @classmethod
    def from_notion_page(cls, page: dict) -> "CasoRadiologia":
        props = page.get("properties", {})

        def get_text(prop_name: str) -> str:
            prop = props.get(prop_name, {})
            items = prop.get("rich_text", prop.get("title", []))
            return "".join(i["text"]["content"] for i in items)

        fecha = None
        fecha_prop = props.get("FECHA", {}).get("date")
        if fecha_prop and fecha_prop.get("start"):
            fecha = date.fromisoformat(fecha_prop["start"])

        edad = props.get("edad", {}).get("number")

        return cls(
            caso=get_text("Caso"),
            modalidad=get_text("Modalidad"),
            hallazgos=get_text("hallazgos"),
            diferenciales=get_text("diferenciales"),
            fecha=fecha,
            edad=edad,
            que_buscar=get_text("que_buscar") or None,
            red_flags=get_text("red_flags") or None,
            soporte=get_text("soporte") or None,
        )
