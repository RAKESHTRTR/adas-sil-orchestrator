import xml.etree.ElementTree as ET
from runner.sweep import generate_sweep

def test_generate_sweep_creates_matrix(tmp_path):
    files = generate_sweep(
        "scenarios/aeb_cutin_template.xosc",
        str(tmp_path),
        ego_speeds=[15.0, 22.0],
        target_speeds=[25.0, 30.0],
    )
    assert len(files) == 4
    root = ET.parse(files[-1]).getroot()
    vals = {p.attrib["name"]: p.attrib["value"] for p in root.findall(".//ParameterDeclaration")}
    assert vals["EgoSpeed"] == "22.0"
    assert vals["TargetSpeed"] == "30.0"
