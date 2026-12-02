



# ILovePDF
  
Este módulo permite trabalhar com a API do ILovePDF  

*Read this in other languages: [English](Manual_ILovePDF.md), [Português](Manual_ILovePDF.pr.md), [Español](Manual_ILovePDF.es.md)*
  
![banner](imgs/Banner_ILovePDF.png o jpg)
## Como instalar este módulo
  
Para instalar o módulo no Rocketbot Studio, pode ser feito de duas formas:
1. Manual: __Baixe__ o arquivo .zip e descompacte-o na pasta módulos. O nome da pasta deve ser o mesmo do módulo e dentro dela devem ter os seguintes arquivos e pastas: \__init__.py, package.json, docs, example e libs. Se você tiver o aplicativo aberto, atualize seu navegador para poder usar o novo módulo.
2. Automático: Ao entrar no Rocketbot Studio na margem direita você encontrará a seção **Addons**, selecione **Install Mods**, procure o módulo desejado e aperte instalar.  


## Descrição do comando

### Conectar ao ILovePDF
  
Conecte-se à API do ILovePDF
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Chave Pública|Chave Pública|project_public_....|
|Chave Secreta|Chave Secreta|secret_key_....|
|Atribuir resultado à variável|Variável onde o resultado será armazenado|result|

### Imagem para PDF
  
Converte um arquivo de imagem em um arquivo PDF
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Caminho do arquivo|Arquivo de imagem a ser convertido|C:/pasta/arquivo.png|
|Pasta de Imagens|Pasta contendo várias imagens|C:/pasta|
|URL|URL da imagem (ou lista de URLs). Deve terminar com ".jpg" ou ".png"|http://example.com/image.jpg|
|Caminho de Saída|Onde salvar o arquivo resultante|C:/pasta|
|Nome do Arquivo|Nome personalizado para o arquivo gerado. Se deixado vazio, o nome padrão será usado|output_name|
|Atribuir resultado à variável|Variável onde o caminho resultante será armazenado|resultado|

### Office para PDF
  
Converte documentos do Office em PDF
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Caminho do arquivo|Arquivo Office a ser convertido|Selecione um arquivo Office|
|URL|URL do documento|http://example.com/doc.docx|
|Caminho de Saída|Onde salvar o arquivo resultante|C:/pasta|
|Nome do Arquivo|Nome personalizado para o arquivo gerado. Se deixado vazio, o nome padrão será usado|output_name|
|Atribuir resultado à variável|Variável onde o caminho resultante será armazenado|result|

### PDF para JPG
  
Extraia imagens de PDF ou converta para JPG
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Caminho do arquivo|Arquivo PDF a ser convertido|C:/pasta/arquivo.pdf|
|Pasta de PDFs|Pasta contendo vários PDFs|C:/pasta|
|URL|URL do PDF. A URL deve terminar com ".pdf"|http://example.com/doc.pdf|
|Caminho de Saída|Onde salvar o arquivo resultante|C:/pasta|
|Nome do Arquivo|Nome personalizado para o arquivo gerado. Se deixado vazio, o nome padrão será usado|output_name|
|Atribuir resultado à variável|Variável onde o caminho resultante será armazenado|result|

### HTML para PDF
  
Converta conteúdo HTML ou URL em PDF
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|URL|URL da página web a converter|http://example.com|
|Caminho de Saída|Onde salvar o arquivo resultante|C:/pasta|
|Nome do Arquivo|Nome personalizado para o arquivo gerado. Se deixado vazio, o nome padrão será usado|output_name|
|Atribuir resultado à variável|Variável onde o caminho resultante será armazenado|result|

### OCR PDF
  
Converta PDF digitalizado em PDF pesquisável
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Caminho do arquivo|Arquivo PDF a ser processado|C:/pasta/arquivo.pdf|
|Pasta de PDFs|Pasta contendo vários PDFs|C:/pasta|
|URL|URL do PDF. A URL deve terminar com ".pdf"|http://example.com/doc.pdf|
|Caminho de Saída|Onde salvar o arquivo resultante|C:/pasta|
|Nome do Arquivo|Nome personalizado para o arquivo gerado. Se deixado vazio, o nome padrão será usado|output_name|
|Atribuir resultado à variável|Variável onde o caminho resultante será armazenado|result|

### Comprimir PDF
  
Reduza o tamanho do arquivo PDF
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Nível de Compressão|Nível de compressão aplicado ao PDF. 
 Baixo Compressão mínima com alta fidelidade 
 Recomendado Compressão equilibrada e fidelidade 
 Extremo Compressão máxima com baixa fidelidade|Selecione o nível de compressão|
|Caminho do arquivo|Arquivo PDF a ser processado|C:/pasta/arquivo.pdf|
|Pasta de PDFs|Pasta contendo vários PDFs|C:/pasta|
|URL|URL do PDF. A URL deve terminar com ".pdf"|http://example.com/doc.pdf|
|Caminho de Saída|Onde salvar o arquivo resultante|C:/pasta|
|Nome do Arquivo|Nome personalizado para o arquivo gerado. Se deixado vazio, o nome padrão será usado|output_name|
|Atribuir resultado à variável|Variável onde o caminho resultante será armazenado|result|

### Dividir PDF
  
Divida um arquivo PDF por intervalos ou partes fixas
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Tipo de Divisão|Escolha como dividir o PDF|Selecione o tipo de divisão|
|Intervalo Fixo|Número de páginas por arquivo (para Intervalo Fixo)|2|
|Intervalos|Intervalos de páginas para dividir (para Intervalos Personalizados)|1-5, 6-10|
|Caminho do arquivo|Arquivo PDF a ser processado|C:/pasta/arquivo.pdf|
|Pasta de PDFs|Pasta contendo vários PDFs|C:/pasta|
|URL|URL do PDF. A URL deve terminar com ".pdf"|http://example.com/doc.pdf|
|Caminho de Saída|Onde salvar o arquivo resultante|C:/pasta|
|Nome do Arquivo|Nome personalizado para o arquivo gerado. Se deixado vazio, o nome padrão será usado|output_name|
|Atribuir resultado à variável|Variável onde o caminho resultante será armazenado|resultado|
