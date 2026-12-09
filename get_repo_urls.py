#!/usr/bin/env python3
import os
import sys
import subprocess

def get_remote_origin_url(repo_path):
    """
    Retorna la URL del remote 'origin' para el repositorio en repo_path.
    Si no existe o hay error, retorna un mensaje descriptivo.
    """
    try:
        # Ejecuta el comando git en la carpeta del repositorio
        result = subprocess.run(
            ['git', 'config', '--get', 'remote.origin.url'],
            cwd=repo_path,
            capture_output=True,
            text=True,
            check=False  # No lanza excepción, podemos revisar returncode
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()
        elif result.returncode != 0:
            # El comando falló: no es un repo git o no tiene remote.origin.url
            return "no es un repositorio git o no tiene remote 'origin'"
        else:
            return "remote 'origin' no configurado"
    except FileNotFoundError:
        return "Git no está instalado o no se encuentra en el PATH"
    except Exception as e:
        return f"error inesperado: {str(e)}"

def main():
    # Directorio raíz: si se pasa como argumento, se usa; si no, el actual
    root_dir = sys.argv[1] if len(sys.argv) > 1 else '.'
    root_dir = os.path.abspath(root_dir)

    if not os.path.isdir(root_dir):
        print(f"Error: '{root_dir}' no es un directorio válido.")
        sys.exit(1)

    # Archivo de salida
    output_file = os.path.join(root_dir, 'repo_urls.md')

    # Recorrer solo las subcarpetas directas (no recursivo)
    items = os.listdir(root_dir)
    subdirs = [item for item in items if os.path.isdir(os.path.join(root_dir, item))]

    if not subdirs:
        print("No se encontraron subcarpetas en el directorio especificado.")
        return

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("# URLs de repositorios Git locales\n\n")
        f.write("Formato: `nombre_carpeta -> URL_del_remote_origin`\n\n")

        for subdir in sorted(subdirs):
            full_path = os.path.join(root_dir, subdir)
            url = get_remote_origin_url(full_path)
            f.write(f"{subdir} -> {url}\n")

    print(f"Resultados guardados en: {output_file}")

if __name__ == "__main__":
    main()