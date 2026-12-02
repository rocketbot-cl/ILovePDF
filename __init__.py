# coding: utf-8
"""
Base para desarrollo de modulos externos.
Para obtener el modulo/Funcion que se esta llamando:
     GetParams("module")

Para obtener las variables enviadas desde formulario/comando Rocketbot:
    var = GetParams(variable)
    Las "variable" se define en forms del archivo package.json

Para modificar la variable de Rocketbot:
    SetVar(Variable_Rocketbot, "dato")

Para obtener una variable de Rocketbot:
    var = GetVar(Variable_Rocketbot)

Para obtener la Opcion seleccionada:
    opcion = GetParams("option")

Para instalar librerias se debe ingresar por terminal a la carpeta "libs"

    pip install <package> -t .
"""
import os
import sys
import traceback

GetParams = GetParams # type: ignore
SetVar = SetVar # type: ignore
PrintException = PrintException # type: ignore

base_path = tmp_global_obj["basepath"] # type: ignore
cur_path = base_path + 'modules' + os.sep + 'ILovePDF' + os.sep + 'libs' + os.sep

if cur_path not in sys.path:
    sys.path.append(cur_path)

import ilovepdf  # type: ignore

global mod_ilovepdf_keys

try:
    if not mod_ilovepdf_keys: #type:ignore
        mod_ilovepdf_keys = None
except NameError:
    mod_ilovepdf_keys = None

module = GetParams("module")


def to_list(value):
    if not value:
        return []
    
    if isinstance(value, list):
        return [str(v).strip() for v in value if str(v).strip()]
    
    return [str(value).strip()]

global add_inputs
def add_inputs(task, files=None, urls=None):
    if urls:
        print(urls)
        for item in urls:
            task.add_file_from_url(item)
    if files:
        for item in files:
            task.add_file(item)


def load_task_inputs(task, file_path="", files_folder="", urls=None):
    if not file_path and not files_folder and not urls:
        raise Exception("Files or URLs not provided for processing")

    if file_path or files_folder:
        images = []

        if file_path:
            if not os.path.isfile(file_path):
                raise Exception("Invalid file path")
            images = [file_path]
            
        if files_folder:
            if not os.path.isdir(files_folder):
                raise Exception("Invalid folder path")

            for f in os.scandir(files_folder):

                if f.is_file():
                    images.append(f.path)

        add_inputs(task, files=images)

    if urls:
        add_inputs(task, urls=urls)


try: 
    if module == "connect":
        result = GetParams("result")
        public_key = GetParams("public_key") or ""
        secret_key = GetParams("secret_key") or ""
        try:
            if not public_key:
                raise Exception("Public Key field cannot be left empty")
            if not secret_key:
                raise Exception("Secret Key field cannot be left empty")

            mod_ilovepdf_keys = (public_key.strip(), secret_key.strip())
            SetVar(result, True)

        except Exception as e:
            SetVar(result, False)
            raise e

    if module != "connect" and not mod_ilovepdf_keys:
        raise Exception("Please connect to ILovePDF before using this module")

    if module == "image_to_pdf":
        file_path = GetParams("file_path") or ""
        files_folder = GetParams("files_folder") or ""
        urls = to_list(GetParams("url") or "")
        output_path = GetParams("output_path") or ""
        file_name = GetParams("file_name") or ""
        result = GetParams("result") or ""

        try:
            if not output_path:
                raise Exception("Output folder is required")

            public_key, secret_key = mod_ilovepdf_keys
            task = ilovepdf.ImagePdfTask(public_key, secret_key)

            load_task_inputs(task, file_path=file_path, files_folder=files_folder, urls=urls)
            
            res = task.execute()

            if file_name:
                default_filename = task.result.get("download_filename", "")
                extension =  os.path.splitext(default_filename)[1]
                file_name += extension
                task.set_output_filename(file_name)

            task.download(output_path)   

            output_name = task.output_filename if file_name else task.output_file_name
            final_path = os.path.join(output_path, output_name) 
            SetVar(result, final_path)

        except Exception as e:
            SetVar(result, False)
            raise e

    if module == "office_to_pdf":
        file_path = GetParams("file_path") or ""
        urls = to_list(GetParams("url") or "")
        output_path = GetParams("output_path") or ""
        file_name = GetParams("file_name") or ""
        result = GetParams("result") or ""

        try:
            if not output_path:
                raise Exception("Output folder is required")
            
            public_key, secret_key = mod_ilovepdf_keys
            task = ilovepdf.OfficePdfTask(public_key, secret_key)

            load_task_inputs(task, file_path=file_path, urls=urls)
            
            task.execute()

            if file_name:
                default_filename = task.result.get("download_filename", "")
                extension =  os.path.splitext(default_filename)[1]
                file_name += extension
                task.set_output_filename(file_name)

            task.download(output_path)

            output_name = task.output_filename if file_name else task.output_file_name
            final_path = os.path.join(output_path, output_name) 
            SetVar(result, final_path)

        except Exception as e:
            SetVar(result, False)
            raise e

    if module == "pdf_to_jpg":
        file_path = GetParams("file_path") or ""
        files_folder = GetParams("files_folder") or ""
        urls = to_list(GetParams("url") or "")
        output_path = GetParams("output_path") or ""
        file_name = GetParams("file_name") or ""
        result = GetParams("result") or ""

        try:
            if not output_path:
                raise Exception("Output folder is required")
            
            public_key, secret_key = mod_ilovepdf_keys
            task = ilovepdf.PdfToJpgTask(public_key, secret_key)

            load_task_inputs(task, file_path=file_path, files_folder=files_folder, urls=urls)

            res = task.execute()

            if file_name:
                default_filename = task.result.get("download_filename", "")
                extension =  os.path.splitext(default_filename)[1]
                file_name += extension
                task.set_output_filename(file_name)

            task.download(output_path)

            output_name = task.output_filename if file_name else task.output_file_name
            final_path = os.path.join(output_path, output_name) 
            SetVar(result, final_path)
        except Exception as e:
            SetVar(result, False)
            raise e

    if module == "html_to_pdf":
        urls = to_list(GetParams("url") or "")
        output_path = GetParams("output_path") or ""
        file_name = GetParams("file_name") or ""
        result = GetParams("result") or ""

        try: 
            if not output_path:
                raise Exception("Output folder is required")

            public_key, secret_key = mod_ilovepdf_keys
            task = ilovepdf.HtmlToPdfTask(public_key, secret_key)

            load_task_inputs(task, urls=urls)

            res = task.execute()
            if file_name:
                default_filename = task.result.get("download_filename", "")
                extension =  os.path.splitext(default_filename)[1]
                file_name += extension
                task.set_output_filename(file_name)

            task.download(output_path)

            output_name = task.output_filename if file_name else task.output_file_name
            final_path = os.path.join(output_path, output_name) 
            SetVar(result, final_path)
        except Exception as e:
            SetVar(result, False)
            raise e

    if module == "ocr_pdf":
        file_path = GetParams("file_path") or ""
        files_folder = GetParams("files_folder") or ""
        urls = to_list(GetParams("url") or "")
        output_path = GetParams("output_path") or ""
        file_name = GetParams("file_name") or ""
        result = GetParams("result") or ""

        try:
            if not output_path:
                raise Exception("Output folder is required")
            
            public_key, secret_key = mod_ilovepdf_keys
            task = ilovepdf.PdfOcrTask(public_key, secret_key)

            load_task_inputs(task, file_path=file_path, files_folder=files_folder, urls=urls)

            task.execute()

            if file_name:
                default_filename = task.result.get("download_filename", "")
                extension =  os.path.splitext(default_filename)[1]
                file_name += extension
                task.set_output_filename(file_name)

            task.download(output_path)

            output_name = task.output_filename if file_name else task.output_file_name
            final_path = os.path.join(output_path, output_name) 
            SetVar(result, final_path)
        except Exception as e:
            SetVar(result, False)
            raise e

    if module == "compress_pdf":
        compression = (GetParams("compression_level") or "recommended").strip().lower()
        file_path = GetParams("file_path") or ""
        files_folder = GetParams("files_folder") or ""
        urls = to_list(GetParams("url") or "")
        output_path = GetParams("output_path") or ""
        file_name = GetParams("file_name") or ""
        result = GetParams("result") or ""

        try:
            if not output_path:
                raise Exception("Output folder is required")
            
            public_key, secret_key = mod_ilovepdf_keys
            task = ilovepdf.CompressTask(public_key, secret_key)                          
            task.compression_level = compression

            load_task_inputs(task, file_path=file_path, files_folder=files_folder, urls=urls)

            task.execute()
            if file_name:
                default_filename = task.result.get("download_filename", "")
                extension =  os.path.splitext(default_filename)[1]
                file_name += extension
                task.set_output_filename(file_name)

            task.download(output_path)

            output_name = task.output_filename if file_name else task.output_file_name
            final_path = os.path.join(output_path, output_name) 
            SetVar(result, final_path)
        except Exception as e:
            SetVar(result, False)
            raise e

    if module == "split_pdf":
        split_type = (GetParams("split_type") or "").strip().lower()
        fixed_range = GetParams("fixed_range") or ""
        ranges = GetParams("ranges") or ""
        file_path = GetParams("file_path") or ""
        files_folder = GetParams("files_folder") or ""
        urls = to_list(GetParams("url") or "")
        output_path = GetParams("output_path") or ""
        file_name = GetParams("file_name") or ""
        result = GetParams("result") or ""

        try:
            if not output_path:
                raise Exception("Output folder is required")

            
            public_key, secret_key = mod_ilovepdf_keys
            task = ilovepdf.SplitTask(public_key, secret_key)
            load_task_inputs(task, file_path=file_path, files_folder=files_folder, urls=urls)

            if split_type == "fixed_range":
                
                if not fixed_range or int(fixed_range) <= 0:
                    raise Exception("Pages per file must be a positive number")
    
                task.fixed_range = int(fixed_range)

            elif split_type == "ranges":
                if not ranges:
                    raise Exception("Range input cannot be left empty")
                
                task.ranges = ranges.strip()

                    
            task.execute()
            if file_name:
                default_filename = task.result.get("download_filename", "")
                extension =  os.path.splitext(default_filename)[1]
                file_name += extension
                task.set_output_filename(file_name)
                
            task.download(output_path)

            output_name = task.output_filename if file_name else task.output_file_name
            final_path = os.path.join(output_path, output_name) 
            SetVar(result, final_path)
        except Exception as e:
            SetVar(result, False)
            raise e

except Exception as e:
    PrintException()
    traceback.print_exc()
    raise e
