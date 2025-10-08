# Sistema Fuzzy para Ar-Condicionado de Carro

Um simulador inteligente que utiliza lógica fuzzy para controlar automaticamente o ar-condicionado de um veículo, considerando temperatura interna, temperatura externa e umidade.

## 🚗 Sobre o Projeto

Este projeto implementa um sistema de controle fuzzy para simular o comportamento inteligente de um ar-condicionado automotivo. O sistema analisa três variáveis de entrada:

- **Temperatura Interna** (0-40°C)
- **Temperatura Externa** (0-40°C) 
- **Umidade Interna** (0-100%)

E controla três variáveis de saída:

- **Temperatura do Ar** (16-28°C)
- **Velocidade da Ventilação** (1-3)
- **Direção do Ar** (Rosto, Para-brisa, Pés)

## 🧠 Lógica Fuzzy

O sistema utiliza 27 regras fuzzy que consideram todas as combinações possíveis das variáveis de entrada para determinar a melhor configuração do ar-condicionado.

### Funções de Pertinência

- **Temperatura Interna**: Frio, Confortável, Quente
- **Temperatura Externa**: Frio, Moderado, Quente
- **Umidade**: Baixa, Média, Alta
- **Temperatura do Ar**: Frio, Moderado, Quente
- **Velocidade**: Fraca, Média, Forte
- **Direção**: Rosto, Para-brisa, Pés

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**
- **NumPy** - Computação numérica
- **scikit-fuzzy** - Sistema de lógica fuzzy
- **Matplotlib** - Visualização dos gráficos
- **Tkinter** - Interface gráfica

## 📦 Instalação

1. Clone o repositório:
```bash
git clone https://github.com/seu-usuario/sistema-fuzzy-ar-condicionado.git
cd sistema-fuzzy-ar-condicionado
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

## 🚀 Como Usar

Execute o simulador:
```bash
python simulador.py
```

### Interface do Usuário

1. **Ajuste os sliders** para definir:
   - Temperatura interna do veículo
   - Temperatura externa
   - Umidade interna

2. **Clique em "Calcular"** para processar os dados

3. **Visualize os resultados**:
   - Temperatura ideal do ar
   - Velocidade recomendada da ventilação
   - Direção ideal do ar

4. **Gráfico de funções de pertinência** será exibido automaticamente

## 📊 Exemplo de Uso

- **Cenário**: Carro com 25°C interno, 30°C externo, 60% umidade
- **Resultado**: Ar frio, ventilação forte, direção para-brisa

## 🎯 Características

- ✅ Interface gráfica intuitiva
- ✅ 27 regras fuzzy otimizadas
- ✅ Visualização das funções de pertinência
- ✅ Cálculos em tempo real
- ✅ Tratamento de erros

## 📈 Funcionalidades

- **Controle Inteligente**: Sistema adapta-se automaticamente às condições
- **Interface Amigável**: Sliders para fácil configuração
- **Visualização**: Gráficos das funções de pertinência
- **Tempo Real**: Resultados instantâneos





