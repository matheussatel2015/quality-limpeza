# Quality Limpeza

Site estático para Curitiba e região. A foto sala.jpg veio de www.qualitylimpeza.com.br/img/img.jpg. Confirme direitos de uso e revise a marca proposta e o texto de privacidade antes de publicar.

## Publicação
1. Gere os arquivos para o endereço público com `python3 gerar.py https://USUARIO.github.io/quality-limpeza/`. Sem argumento, o gerador usa https://www.qualitylimpeza.com.br/.
2. Confira localmente com `python3 -m http.server 8000` e acesse http://localhost:8000/.
3. Envie os arquivos para a raiz da branch main. No GitHub, em Settings → Pages, escolha Deploy from a branch, main e /(root).
4. Para migrar o domínio, verifique a propriedade no GitHub, configure o domínio personalizado e DNS seguindo https://docs.github.com/pages e preserve os registros de e-mail. Gere de novo com o endereço definitivo, ative HTTPS e teste as páginas.
5. No Google Search Console, valide a propriedade e envie sitemap.xml. Em um projeto sob /quality-limpeza/, o robots.txt só é lido na raiz do host. Atualize o link no Perfil da Empresa no Google.

Edite gerar.py para alterar serviços e textos e gere novamente. Atualize o telefone também em pedido.js e privacidade.html. O formulário abre o WhatsApp e não reserva horários nem armazena pedidos. Não há Analytics ou pixels instalados.
