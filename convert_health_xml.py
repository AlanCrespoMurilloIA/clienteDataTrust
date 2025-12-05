import xml.etree.ElementTree as ET
import pandas as pd
from Blogs import Blogs

# Ruta al archivo export.xml (descomprime el zip de Apple Health)
XML_FILE = "xml/exportar2.xml"

def parse_health_xml(xml_path):
    print("Leyendo archivo XML...")

    tree = ET.parse(xml_path)
    root = tree.getroot()

    records = []

    print("Extrayendo nodos <Record>...")
    for record in root.findall('Record'):
        records.append({
            "type": record.get("type"),
            "sourceName": record.get("sourceName"),
            "sourceVersion": record.get("sourceVersion"),
            "unit": record.get("unit"),
            "creationDate": record.get("creationDate"),
            "startDate": record.get("startDate"),
            "endDate": record.get("endDate"),
            "value": record.get("value")
        })

    print(f"Total registros encontrados: {len(records)}")
    return records

def save_to_csv(records, output_file="apple_health2.csv"):
    print("Guardando CSV...")
    df = pd.DataFrame(records)
    df.to_csv(output_file, index=False)
    print(f"Archivo creado: {output_file}")

if __name__ == "__main__":
    data = parse_health_xml(XML_FILE)
    blog = Blogs("Inicio del Fideicomiso de Datos", "Datos de celulares")

    blog.añadirComentario("Extraccion", "Extraigo datos", "Soy Alejandra")
    blog.añadirComentario("Entrega", "Entregare los datos al fideicomiso", "Soy Alejandra")

    txid = blog.enviar_a_blockchain()
    print("TXID:",txid)
    save_to_csv(data)
