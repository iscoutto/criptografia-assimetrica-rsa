# Comunicação TCP com RSA em Python

Este projeto implementa uma comunicação cliente-servidor em Python utilizando **sockets TCP** com **criptografia RSA (4096 bits)**, desenvolvida de forma autoral, sem o uso de bibliotecas externas de criptografia.

-----

## O que é o RSA?

**RSA** (Rivest–Shamir–Adleman) é um algoritmo de **criptografia assimétrica** que se baseia em propriedades da aritmética modular e na dificuldade de fatorar números inteiros muito grandes.

Cada participante gera duas chaves:

  * **Chave pública (e, n):** usada para **criptografar** mensagens.
  * **Chave privada (d, n):** usada para **descriptografar** mensagens.

O valor **n** é obtido a partir do produto de dois primos muito grandes (**p** e **q**). Como fatorar **n** é impraticável com números de 4096 bits, o RSA garante segurança contra interceptação.

**Processo básico:**

1.  Convertemos a mensagem (**M**) em um número inteiro.
2.  **Criptografia:** $C = M^e \mod n$
3.  **Descriptografia:** $M = C^d \mod n$

-----

## Como funciona este projeto

### Troca de chaves públicas

  * O servidor envia sua chave pública para o cliente.
  * O cliente envia sua chave pública para o servidor.

### Envio da mensagem

  * O cliente digita uma frase em minúsculo.
  * Essa frase é convertida em número e criptografada com a chave pública do servidor.
  * O número criptografado (**ciphertext**) é enviado pela rede.

### Processamento no servidor

  * O servidor recebe o ciphertext.
  * Descriptografa com sua chave privada, recuperando a mensagem original.
  * Converte a mensagem para **maiúsculo**.
  * Recripta a resposta com a chave pública do cliente.

### Resposta no cliente

  * O cliente recebe o ciphertext do servidor.
  * Descriptografa com sua chave privada.
  * Exibe a mensagem em maiúsculo no terminal.

Em qualquer captura de rede, como no Wireshark, aparecem apenas **números grandes** (chaves públicas e mensagens criptografadas). O texto original nunca trafega de forma legível.

-----

## Estrutura dos arquivos

### `server.py`

  * Cria um servidor TCP na porta **1300**.
  * Gera chaves RSA de 4096 bits.
  * Envia sua chave pública ao cliente e recebe a chave pública do cliente.
  * Recebe a mensagem criptografada, descriptografa e converte para maiúsculo.
  * Recriptografa a resposta e envia de volta.
  * Exibe no terminal:
      * Ciphertext recebido.
      * Mensagem descriptografada.
      * Ciphertext enviado.

### `client.py`

  * Conecta-se ao servidor via TCP.
  * Gera suas próprias chaves RSA de 4096 bits.
  * Recebe a chave pública do servidor e envia a sua.
  * Solicita ao usuário uma mensagem em minúsculo.
  * Criptografa com a chave pública do servidor e a envia.
  * Recebe a resposta criptografada do servidor.
  * Descriptografa e exibe o texto em maiúsculo.
  * Exibe no terminal a mensagem final descriptografada.

-----

## Exemplo de execução

### Cliente

```
Digite a mensagem em minúsculo: hello world
Resposta recebida do servidor: HELLO WORLD
```

### Servidor

```
Servidor RSA aguardando conexão...
Conexão estabelecida com: ('192.168.0.10', 54321)
Encrypted message (ciphertext) received: 98234729384723948723948729384723...
Mensagem recebida (decrypted): hello world
Convertido para: HELLO WORLD
Encrypted response (ciphertext) to send: 28734682734682734682734682734682...
```

-----

## Conceitos principais usados

  * **RSA (Rivest–Shamir–Adleman):** Criptografia assimétrica baseada em fatoração.
  * **Miller–Rabin:** Teste de primalidade probabilístico para a geração de primos grandes.
  * **Sockets TCP:** Comunicação confiável entre cliente e servidor.
  * **4096 bits:** Nível de segurança recomendado para o RSA moderno.

Este projeto demonstra na prática como aplicar a **criptografia RSA em uma comunicação de rede**, garantindo que dados sensíveis não possam ser interceptados de forma legível.
