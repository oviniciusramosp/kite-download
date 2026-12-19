# Extensões do Chrome

> Instalar extensões do Chrome, escolher os perfis e os sites em que elas rodam

O Savanna roda extensões feitas para o Chrome com o mesmo motor das extensões do Safari. Precisa do macOS 15.4 ou mais novo.

## Adicionar

- **Pela Chrome Web Store**: abra a página da extensão no Savanna e clique em **Adicionar ao Savanna**, dentro da barra de endereço. Também dá para colar o link em **Ajustes › Extensões**.
- **Por arquivo ou pasta**: em **Ajustes › Extensões**, clique em **Adicionar Pasta ou Arquivo .crx** e escolha a pasta da extensão (com o `manifest.json`), um `.crx` ou um `.zip`.

Antes de entrar, o Savanna mostra o que a extensão poderá fazer. Nada é instalado até você clicar em **Adicionar**. Se ela usa algo que só o Chrome tem e o Savanna ainda não adapta, o aviso aparece ali.

## Botão na Barra

Cada extensão ligada no perfil ganha um botão na barra do topo, com o ícone e o número que ela mostrar. O clique abre o popup dela. Com o clique direito:

- **Permitir** ou **Bloquear** no site da aba atual.
- **Ler e Alterar Todos os Sites**: desligado, ela só entra nos sites que você permitir.
- **Abrir Painel Lateral**, quando ela tem um.
- **Opções da Extensão**, quando ela tem.

## O Que Só o Chrome Tem

Algumas extensões usam partes que só existem no Chrome. O Savanna adapta as mais comuns:

- **Painel lateral**: abre à direita da página, como as Notas do Meet. Se a extensão pede, o clique no botão dela abre e fecha o painel.
- **Página escondida** (`offscreen`): roda fora da janela, enquanto a extensão precisar.
- **Apps do Mac** (native messaging): o Savanna acha o app registrado para o Chrome, o Chromium, o Brave, o Edge ou para o próprio Savanna (em `~/Library/Application Support/Kite/NativeMessagingHosts`), e só o abre para as extensões que o app aceita.

## Perfis e Dados

Em **Ajustes › Extensões**, o botão de mais opções de cada extensão escolhe os perfis em que ela roda. Cada perfil guarda os dados dela à parte, como a sessão dele. Janelas privadas não rodam extensões.

**Atualizar da Pasta** lê de novo a pasta de onde a extensão veio, útil para quem está criando uma. **Remover** apaga a extensão e os dados dela em todos os perfis.

## Memória

Sem extensão ligada no perfil, nada das extensões existe na memória. Cada extensão ligada custa o mesmo que no Safari: a página de fundo dela e os scripts nas páginas. Para desligar tudo, vá em **Ajustes › Recursos** e desligue **Extensões do Chrome**. Elas continuam instaladas.
