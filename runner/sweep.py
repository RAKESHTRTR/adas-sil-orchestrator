import itertools
import xml.etree.ElementTree as ET
from pathlib import Path

def generate_sweep(
    template_xosc: str,
    out_dir: str,
    ego_speeds: list[float],
    target_speeds: list[float],
) -> list[str]:
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    template_dir = Path(template_xosc).resolve().parent
    generated = []

    for ego_spd, tgt_spd in itertools.product(ego_speeds, target_speeds):
        tree = ET.parse(template_xosc)
        root = tree.getroot()

        # Override ParameterDeclarations cleanly
        for param in root.findall(".//ParameterDeclaration"):
            if param.attrib.get("name") == "EgoSpeed":
                param.attrib["value"] = str(ego_spd)
            elif param.attrib.get("name") == "TargetSpeed":
                param.attrib["value"] = str(tgt_spd)

        # Resolve relative LogicFile (.xodr) path so .xosc runs from any temp dir
        logic = root.find(".//RoadNetwork/LogicFile")
        if logic is not None and "filepath" in logic.attrib:
            resolved_map = (template_dir / logic.attrib["filepath"]).resolve()
            logic.attrib["filepath"] = str(resolved_map)

        out_file = Path(out_dir) / f"cutin_ego{int(ego_spd)}_tgt{int(tgt_spd)}.xosc"
        tree.write(out_file, encoding="utf-8", xml_declaration=True)
        generated.append(str(out_file))

    return generated
