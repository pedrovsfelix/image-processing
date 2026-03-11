# Processamento de Imagem
Projeto de visão computacional aplicado à Indústria 4.0, utilizando YOLOv8 para detecção de objetos em tempo real e integração com Arduino para acionamento de dispositivos físicos.

O sistema utiliza uma webcam para detectar garrafas através de um modelo de detecção de objetos e envia sinais via comunicação serial para um Arduino, que pode acionar LEDs, alarmes ou outros atuadores.

## Exemplos de Aplicações
Este tipo de solução pode ser utilizado em diversos cenários de automação e visão computacional.

### Indústria 4.0
- Detecção de objetos em linhas de produção
- Controle de qualidade automatizado
- Identificação de produtos em esteiras

### Automação
- Acionamento automático de dispositivos
- Sistemas de alerta baseados em visão computacional

### Pesquisa e Educação
- Projetos de visão computacional
- Estudos de Machine Learning aplicado
- Integração Python + Hardware

## Biblioteca Escolhida/Utilizada
- ultralytics -> Biblioteca responsável por executar o modelo YOLOv8.
- opencv-python -> Biblioteca utilizada para processamento de imagem e vídeo.
- pyserial -> Responsável pela comunicação serial entre Python e Arduino.
```
H -> ligar LED
L -> desligar LED
```

## Estrutura do Projeto
```
image-processing/
│
├── main.py (Script principal do projeto)
├── exemple.py (Arquivo auxiliar contendo exemplo de uso do YOLO)
├── validate_bottle.ino
├── .editorconfig (Arquivo para formatação/identação de texto)
├── README.md (Este documento)
└── requirements.txt
```

## Pré-requisitos
Antes de iniciar, verifique se os seguintes requisitos estão atendidos.
### Software
- Python 3 instalado
- Arduino IDE
- Visual Studio Code ou outra IDE

### Hardware
- Arduino (Uno, Nano ou similar)
- Protoboard
- LED
- Resistor (220Ω ou 330Ω)
- Cabos jumper
- Webcam

## Instalação
Clone o repositório:
```
git clone https://github.com/pedrovsfelix/image-processing.git
```
Entre no diretório do projeto:
```
cd image-processing
```
Instale as dependências:
```
pip install -r requirements.txt
```
## Utilizando o Projeto
### Conectar o Arduino
Monte o circuito com:
```
Arduino -> Resistor -> LED -> GND
```
### Upload do código no Arduino
Abra o arquivo:
```
validate_bottle.ino
```
Na Arduino IDE e envie para sua placa.
### Ajustar porta serial no Python
No arquivo main.py, configure a porta correta:
Exemplo Windows:
```
COM5
```
Exemplo Linux:
```
/dev/ttyACM0
```
### Executar o projeto
Execute:
```
python main.py
```
### Funcionamento
O sistema irá:
1. Capturar vídeo da webcam
2. Detectar garrafas utilizando YOLO
3. Se detectar garrafa:
> Envia comando 'H' -> Arduino liga LED
4. Se não detectar garrafa:
> Envia comando 'L' -> Arduino desliga LED

## Demonstração do Fluxo
```
Webcam
   ↓
YOLOv8 Detecta Garrafa
   ↓
Python envia sinal serial
   ↓
Arduino recebe comando
   ↓
LED acende ou apaga
```
## Desenvolvedor
Email: contato@pfelix.com.br</br>
LinkedIn: [Pedro Félix](https://www.linkedin.com/in/pedrovsfelix/)

<table>
  <tr>
    <td align="center">
      <a href="https://github.com/pedrovsfelix" title="Aluno">
        <img src="https://avatars.githubusercontent.com/u/93714667?v=4" width="100px;" alt="Pedro Félix"/><br>
        <sub>
          <b>Pedro Félix</b>
        </sub>
      </a>
    </td>
  </tr>
</table>
