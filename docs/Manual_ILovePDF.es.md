



# ILovePDF
  
Este módulo te permite trabajar con la API de ILovePDF  

*Read this in other languages: [English](Manual_ILovePDF.md), [Português](Manual_ILovePDF.pr.md), [Español](Manual_ILovePDF.es.md)*
  
![banner](imgs/Banner_ILovePDF.png o jpg)
## Como instalar este módulo
  
Para instalar el módulo en Rocketbot Studio, se puede hacer de dos formas:
1. Manual: __Descargar__ el archivo .zip y descomprimirlo en la carpeta modules. El nombre de la carpeta debe ser el mismo al del módulo y dentro debe tener los siguientes archivos y carpetas: \__init__.py, package.json, docs, example y libs. Si tiene abierta la aplicación, refresca el navegador para poder utilizar el nuevo modulo.
2. Automática: Al ingresar a Rocketbot Studio sobre el margen derecho encontrara la sección de **Addons**, seleccionar **Install Mods**, buscar el modulo deseado y presionar install.  


## Descripción de los comandos

### Conectar a ILovePDF
  
Conecta a la API de ILovePDF
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Public Key|Public Key|project_public_....|
|Secret Key|Secret Key|secret_key_....|
|Asignar resultado a variable|Variable donde se almacenará el resultado|resultado|

### Imagen a PDF
  
Convierte un archivo de imagen a un archivo PDF
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Ruta del archivo|Archivo de imagen a convertir|C:/carpeta/archivo.png|
|Carpeta de Imágenes|Carpeta que contiene varias imágenes|C:/carpeta|
|URL|URL de la imagen (o lista de URLs). Debe terminar con ".jpg" o ".png"|http://example.com/image.jpg|
|Ruta de Salida|Donde guardar el archivo resultante|C:/carpeta|
|Nombre de Archivo|Nombre personalizado para el archivo generado. Si se deja vacío, se usará el nombre predeterminado|output_name|
|Asignar resultado a variable|Variable donde se almacenará la ruta de resultado|resultado|

### Office a PDF
  
Convierte documentos de Office a PDF
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Ruta del archivo|Archivo de Office a convertir|Selecciona un archivo de Office|
|URL|URL del documento|http://example.com/doc.docx|
|Ruta de Salida|Donde guardar el archivo resultante|C:/carpeta|
|Nombre de Archivo|Nombre personalizado para el archivo generado. Si se deja vacío, se usará el nombre predeterminado|output_name|
|Asignar resultado a variable|Variable donde se almacenará la ruta de resultado|resultado|

### PDF a JPG
  
Extrae imágenes de PDF o convierte a JPG
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Ruta del archivo|Archivo PDF a convertir|C:/carpeta/archivo.pdf|
|Carpeta de PDFs|Carpeta que contiene varios PDFs|C:/carpeta|
|URL|URL del PDF. La URL debe terminar con ".pdf"|http://example.com/doc.pdf|
|Ruta de Salida|Donde guardar el archivo resultante|C:/carpeta|
|Nombre de Archivo|Nombre personalizado para el archivo generado. Si se deja vacío, se usará el nombre predeterminado|output_name|
|Asignar resultado a variable|Variable donde se almacenará la ruta de resultado|resultado|

### HTML a PDF
  
Convierte contenido HTML o URL a PDF
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|URL|URL de la página web a convertir|http://example.com|
|Ruta de Salida|Donde guardar el archivo resultante|C:/carpeta|
|Nombre de Archivo|Nombre personalizado para el archivo generado. Si se deja vacío, se usará el nombre predeterminado|output_name|
|Asignar resultado a variable|Variable donde se almacenará la ruta de resultado|resultado|

### OCR PDF
  
Convierte un PDF escaneado a un PDF buscable
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Ruta del archivo|Archivo PDF a procesar|C:/carpeta/archivo.pdf|
|Carpeta de PDFs|Carpeta que contiene varios PDFs|C:/carpeta|
|URL|URL del PDF. La URL debe terminar con ".pdf"|http://example.com/doc.pdf|
|Ruta de Salida|Donde guardar el archivo resultante|C:/carpeta|
|Nombre de Archivo|Nombre personalizado para el archivo generado. Si se deja vacío, se usará el nombre predeterminado|output_name|
|Asignar resultado a variable|Variable donde se almacenará la ruta de resultado|resultado|

### Comprimir PDF
  
Reduce el tamaño de un archivo PDF
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Nivel de Compresión|Nivel de compresión aplicado al PDF. 
 Bajo Compresión mínima con alta fidelidad 
 Recomendado Compresión equilibrada y fidelidad 
 Extremo Compresión máxima con baja fidelidad|Selecciona nivel de compresión|
|Ruta del archivo|Archivo PDF a procesar|C:/carpeta/archivo.pdf|
|Carpeta de PDFs|Carpeta que contiene varios PDFs|C:/carpeta|
|URL|URL del PDF. La URL debe terminar con ".pdf"|http://example.com/doc.pdf|
|Ruta de Salida|Donde guardar el archivo resultante|C:/carpeta|
|Nombre de Archivo|Nombre personalizado para el archivo generado. Si se deja vacío, se usará el nombre predeterminado|output_name|
|Asignar resultado a variable|Variable donde se almacenará la ruta de resultado|resultado|

### Dividir PDF
  
Divide un archivo PDF por rangos o partes fijas
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Tipo de División|Elige cómo dividir el PDF|Selecciona el tipo de división|
|Rango Fijo|Número de páginas por archivo (para Rango Fijo)|2|
|Rangos|Rangos de páginas a dividir (para Rangos Personalizados)|1-5, 6-10|
|Ruta del archivo|Archivo PDF a procesar|C:/carpeta/archivo.pdf|
|Carpeta de PDFs|Carpeta que contiene varios PDFs|C:/carpeta|
|URL|URL del PDF. La URL debe terminar con ".pdf"|http://example.com/doc.pdf|
|Ruta de Salida|Donde guardar el archivo resultante|C:/carpeta|
|Nombre de Archivo|Nombre personalizado para el archivo generado. Si se deja vacío, se usará el nombre predeterminado|output_name|
|Asignar resultado a variable|Variable donde se almacenará la ruta de resultado|resultado|
