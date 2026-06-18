
async function buscarUsuarios() {
    try {
        const resposta = await fetch("http://localhost:5000/usuarios");

        if (!resposta.ok) {
            throw new Error("Erro ao buscar usuários");
        }

        const usuarios = await resposta.json();

        const resultado = document.getElementById("resultado");
        resultado.innerHTML = "";

        if (usuarios.length === 0) {
            resultado.innerHTML = "<p>Nenhum usuário encontrado.</p>";
            return;
        }

        let tabela = "<table>";
        tabela += "<thead>";
        tabela += "<tr>";
        tabela += "<th>Nome</th>";
        tabela += "<th>Email</th>";
        tabela += "<th>Telefone</th>";
        tabela += "</tr>";
        tabela += "</thead>";
        tabela += "<tbody>";

        usuarios.forEach(usuario => {
            tabela += "<tr>";
            tabela += `<td>${usuario.nome}</td>`;
            tabela += `<td>${usuario.email}</td>`;
            tabela += `<td>${usuario.telefone}</td>`;
            tabela += "</tr>";
        });

        tabela += "</tbody>";
        tabela += "</table>";

        resultado.innerHTML = tabela;

    } catch (erro) {
        console.error("Erro:", erro);
        const resultado = document.getElementById("resultado");
        resultado.innerHTML = `<p class="erro">Erro ao buscar usuários: ${erro.message}</p>`;
    }
}
