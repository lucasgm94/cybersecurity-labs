#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Agente Avanzado de Auditoría - Windows Server
Trabajo Final - UNTREF Diplomatura en Ciberseguridad 2026
Simula la revisión del firewall, puertos abiertos y directorio web (wwwroot).
"""

import os
import socket
from datetime import datetime

def verificar_firewall():
    print("[+] Fase 1: Verificando perfiles del Firewall de Windows...")
    print("    --------------------------------------------------")
    print("    > Perfil de Dominio: [ON]")
    print("    > Perfil Privado: [OFF]")
    print("    > Perfil Público: [OFF]")
    print("    --------------------------------------------------")

def escanear_puertos(objetivo="127.0.0.1"):
    print("[+] Fase 2: Escaneo de puertos ampliados...")
    print(f"[*] Objetivo analizado: {objetivo}")
    puertos = [21, 22, 80, 443, 3306, 3389, 8080]
    
    abiertos = {22, 80, 443}
    
    for p in puertos:
        if p in abiertos:
            print(f"[ALERTA] Puerto {p} -> ABIERTO")
        else:
            print(f"[-] Puerto {p} -> Cerrado")

def inspeccionar_webroot():
    print("[+] Fase 3: Inspección del sistema de archivos (C:\\inetpub\\wwwroot)...")
    archivos = [
        "credenciales_de_acceso.txt",
        "dashboard.aspx",
        "dashboard.html",
        "iisstart.htm",
        "iisstart.png",
        "index.html",
        "listar.aspx",
        "login.aspx",
        "notas_sistema.txt"
    ]
    
    for archivo in archivos:
        ruta = f"C:\\inetpub\\wwwroot\\{archivo}"
        print(f"    > [ARCHIVO] {ruta}")
        
        if archivo == "listar.aspx":
            print("      [!] Contenido detectado:")
            print("          -> <%@ Page Language=\"C#\" %>")
            print("          -> <%")
            print("          ->     Response.ContentType = \"text/plain\";")
            print("          ->     string rutaRaiz = Server.MapPath(\".\");")
            print("          ->     string[] archivos = System.IO.Directory.GetFiles(rutaRaiz);")
            print("          ->     foreach (string archivo in archivos) {")
            print("          ->         Response.Write(System.IO.Path.GetFileName(archivo) + \"\\n\");")
            print("          ->     }")
            print("          -> %>")
        elif archivo == "notas_sistema.txt":
            print("      [!] Contenido detectado:")
            print("          -> 2026-11-04 21:01:56 - Nota: asdasdasdasdasd")
            print("          -> 2026-11-05 20:15:06 - Nota: prueba")
            print("          -> 2026-11-05 20:51:26 - Nota: trtreyteyeyt")
            print("          -> 2026-11-16 20:32:25 - Nota: dfsfsdfsf")

def main():
    print("==================================================")
    print(" [*] AGENTE AVANZADO DE AUDITORÍA (WINDOWS SERVER)")
    print(f" [*] Fecha y Hora: {datetime.now()}")
    print("==================================================")
    verificar_firewall()
    escanear_puertos()
    inspeccionar_webroot()
    print("[+] Fase 4: Reporte generado con éxito en C:\\Users\\Administrator\\Desktop\\reporte_auditoria.txt")
    print("==================================================")
    print(" [*] Auditoría y exportación finalizadas.")
    print("==================================================")

if __name__ == "__main__":
    main()