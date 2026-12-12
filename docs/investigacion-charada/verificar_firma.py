#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verificador de firmas para la auditoria morfologica de la Charada.

Uso (Colab o consola):
    python verificar_firma.py auditoria_morfologia_relaciones_historico_v1_1.json

Comprueba dos cosas:
  1) SHA-256 de los bytes completos del archivo.
  2) SHA-256 canonico interno (json.dumps sort_keys=True, separators=(",",":"),
     ensure_ascii=False, excluyendo el objeto "integrity"), tal como declara
     el propio documento, y lo compara con su campo integrity.
"""
import hashlib
import json
import sys


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def canonico_interno(path):
    with open(path, "r", encoding="utf-8") as f:
        doc = json.load(f)
    sin_integrity = {k: v for k, v in doc.items() if k != "integrity"}
    canon = json.dumps(sin_integrity, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return canon.encode("utf-8")


def main():
    if len(sys.argv) < 2:
        print("Uso: python verificar_firma.py <auditoria.json>")
        return
    path = sys.argv[1]
    with open(path, "rb") as f:
        data = f.read()
    print("Archivo           :", path)
    print("Tamano            :", len(data), "bytes")
    print("SHA-256 archivo   :", sha256_bytes(data))
    try:
        canon = canonico_interno(path)
        h = sha256_bytes(canon)
        with open(path, "r", encoding="utf-8") as f:
            doc = json.load(f)
        declarada = (doc.get("integrity") or {}).get("sha256_excluding_integrity", "")
        print("SHA-256 canonico  :", h)
        print("Firma declarada   :", declarada)
        if declarada and h == declarada:
            print("RESULTADO: la firma interna CUADRA con la canonicalizacion documentada. VERIFICADO")
        else:
            print("RESULTADO: la firma interna NO cuadra con la canonicalizacion documentada.")
            print("  Esto no implica manipulacion: la herramienta original pudo serializar")
            print("  numeros o Unicode de otra forma. Reportar y documentar la diferencia.")
    except Exception as e:
        print("No se pudo verificar la firma interna:", e)


if __name__ == "__main__":
    main()
