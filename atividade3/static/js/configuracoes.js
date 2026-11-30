
document.addEventListener('DOMContentLoaded', function () {

    const botaoTema = document.getElementById('themeToggle');
    const iconeTema = document.getElementById('themeIcon');

    if (!botaoTema || !iconeTema) {
        return;
    }

    function aplicarTema(tema) {

        document.documentElement.setAttribute('data-theme', tema);

        if (tema === 'dark') {

            iconeTema.classList.remove('bi-sun');
            iconeTema.classList.add('bi-moon');

            botaoTema.setAttribute('title', 'Ativar tema claro');
            botaoTema.setAttribute('aria-label', 'Ativar tema claro');
            botaoTema.setAttribute('aria-pressed', 'true');

        } else {

            iconeTema.classList.remove('bi-moon');
            iconeTema.classList.add('bi-sun');

            botaoTema.setAttribute('title', 'Ativar tema escuro');
            botaoTema.setAttribute('aria-label', 'Ativar tema escuro');
            botaoTema.setAttribute('aria-pressed', 'false');

        }

    }

    // Recupera o tema salvo ou utiliza o tema claro.
    const temaSalvo = localStorage.getItem('hotelsystem-theme') || 'light';

    aplicarTema(temaSalvo);

    // Alterna entre os temas ao clicar no botão.
    botaoTema.addEventListener('click', function () {

        const temaAtual = document.documentElement.getAttribute('data-theme');

        const novoTema = temaAtual === 'dark' ? 'light' : 'dark';

        localStorage.setItem('hotelsystem-theme', novoTema);

        aplicarTema(novoTema);

    });

});
