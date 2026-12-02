import xml.etree.ElementTree as ET

def test_straight_2lane_opendrive_valid():
    tree = ET.parse("maps/straight_2lane.xodr")
    root = tree.getroot()
    assert root.tag == "OpenDRIVE"
    road = root.find("road")
    assert road is not None and float(road.attrib["length"]) == 500.0
    lanes = [l.attrib["id"] for l in root.findall(".//right/lane")]
    assert lanes == ["-1", "-2"]
