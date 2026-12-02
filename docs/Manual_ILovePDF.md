



# ILovePDF
  
This module allows you to work with the ILovePDF API  

*Read this in other languages: [English](Manual_ILovePDF.md), [Português](Manual_ILovePDF.pr.md), [Español](Manual_ILovePDF.es.md)*
  
![banner](imgs/Banner_ILovePDF.png o jpg)
## How to install this module
  
To install the module in Rocketbot Studio, it can be done in two ways:
1. Manual: __Download__ the .zip file and unzip it in the modules folder. The folder name must be the same as the module and inside it must have the following files and folders: \__init__.py, package.json, docs, example and libs. If you have the application open, refresh your browser to be able to use the new module.
2. Automatic: When entering Rocketbot Studio on the right margin you will find the **Addons** section, select **Install Mods**, search for the desired module and press install.  


## Description of the commands

### Connect to ILovePDF
  
Connect to the ILovePDF API
|Parameters|Description|example|
| --- | --- | --- |
|Public Key|Public Key|project_public_....|
|Secret Key|Secret Key|secret_key_....|
|Assign result to variable|Variable where the result is to be stored|result|

### Image to PDF
  
Converts an image file to a PDF file
|Parameters|Description|example|
| --- | --- | --- |
|File Path|Image file to be converted|C:/folder/file.png|
|Images Folder|Folder containing multiple images|C:/folder|
|URL|URL of the image (or list of URLs). It must end with ".jpg" or ".png"|http://example.com/image.jpg|
|Output Path|Where to save the resulting file|C:/folder|
|File Name|Custom name for the generated file. If left empty, the default name will be used|output_name|
|Assign result to variable|Variable where the result path is to be stored|result|

### Office to PDF
  
Converts Office documents to PDF
|Parameters|Description|example|
| --- | --- | --- |
|File Path|Office file to be converted|Select an Office file|
|URL|URL of the document|http://example.com/doc.docx|
|Output Path|Where to save the resulting file|C:/folder|
|File Name|Custom name for the generated file. If left empty, the default name will be used|output_name|
|Assign result to variable|Variable where the result path is to be stored|result|

### PDF to JPG
  
Extract images from PDF or convert to JPG
|Parameters|Description|example|
| --- | --- | --- |
|File Path|PDF file to be converted|C:/folder/file.pdf|
|PDFs Folder|Folder containing multiple PDFs|C:/folder|
|URL|URL of the PDF. URL must end with ".pdf"|http://example.com/doc.pdf|
|Output Path|Where to save the resulting file|C:/folder|
|File Name|Custom name for the generated file. If left empty, the default name will be used|output_name|
|Assign result to variable|Variable where the result path is to be stored|result|

### HTML to PDF
  
Convert HTML content or URL to PDF
|Parameters|Description|example|
| --- | --- | --- |
|URL|URL of the webpage to convert|http://example.com|
|Output Path|Where to save the resulting file|C:/folder|
|File Name|Custom name for the generated file. If left empty, the default name will be used|output_name|
|Assign result to variable|Variable where the result path is to be stored|result|

### OCR PDF
  
Convert scanned PDF to searchable PDF
|Parameters|Description|example|
| --- | --- | --- |
|File Path|PDF file to process|C:/folder/file.pdf|
|PDFs Folder|Folder containing multiple PDFs|C:/folder|
|URL|URL of the PDF. URL must end with ".pdf"|http://example.com/doc.pdf|
|Output Path|Where to save the resulting file|C:/folder|
|File Name|Custom name for the generated file. If left empty, the default name will be used|output_name|
|Assign result to variable|Variable where the result path is to be stored|result|

### Compress PDF
  
Reduce PDF file size
|Parameters|Description|example|
| --- | --- | --- |
|Compression Level|Level of compression applied to the PDF. 
 Low Minimal compression with high fidelity 
 Recommended Balanced compression and fidelity 
 Extreme Maximum compression with low fidelity|Select compression level|
|File Path|PDF file to process|C:/folder/file.pdf|
|PDFs Folder|Folder containing multiple PDFs|C:/folder|
|URL|URL of the PDF. URL must end with ".pdf"|http://example.com/doc.pdf|
|Output Path|Where to save the resulting file|C:/folder|
|File Name|Custom name for the generated file. If left empty, the default name will be used|output_name|
|Assign result to variable|Variable where the result path is to be stored|result|

### Split PDF
  
Split a PDF file by ranges or fixed parts
|Parameters|Description|example|
| --- | --- | --- |
|Split Type|Choose how to split the PDF|Select split type|
|Fixed Range|Number of pages per split file (for Fixed Range)|2|
|Ranges|Page ranges to split (for Custom Ranges)|1-5, 6-10|
|File Path|PDF file to process|C:/folder/file.pdf|
|PDFs Folder|Folder containing multiple PDFs|C:/folder|
|URL|URL of the PDF. URL must end with ".pdf"|http://example.com/doc.pdf|
|Output Path|Where to save the resulting file|C:/folder|
|File Name|Custom name for the generated file. If left empty, the default name will be used|output_name|
|Assign result to variable|Variable where the result path is to be stored|result|
