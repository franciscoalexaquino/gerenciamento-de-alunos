import json

# Dados extraídos manualmente do PDF visualizado
# Estrutura: Nome do aluno, notas por disciplina, faltas por disciplina, média geral, total de faltas

disciplinas = [
    "ARTE", "BIOLOGIA", "EDUCAÇÃO FÍSICA", "FILOSOFIA", "FÍSICA", "GEOGRAFIA", 
    "HISTÓRIA", "INGLÊS", "LÍNGUA PORTUGUESA", "MATEMÁTICA", "QUÍMICA", 
    "SOCIOLOGIA", "FC", "EO"
]

# Dados extraídos da primeira página
alunos_pagina1 = [
    {
        "nome": "ANA BEATRIZ DA SILVA MARACO",
        "notas": {"ARTE": 10.0, "BIOLOGIA": 0.0, "EDUCAÇÃO FÍSICA": 8.5, "FILOSOFIA": 0.0, "FÍSICA": 10.0, "GEOGRAFIA": 0.0, "HISTÓRIA": 8.8, "INGLÊS": 0.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 8.0, "QUÍMICA": 2.0, "SOCIOLOGIA": 10.0, "FC": 1.0, "EO": 10.0},
        "faltas": {"ARTE": 0.0, "BIOLOGIA": 0.0, "EDUCAÇÃO FÍSICA": 9.6, "FILOSOFIA": 0.0, "FÍSICA": 8.8, "GEOGRAFIA": 2.0, "HISTÓRIA": 7.3, "INGLÊS": 1.0, "LÍNGUA PORTUGUESA": 8.0, "MATEMÁTICA": 0.0, "QUÍMICA": 9.8, "SOCIOLOGIA": 0.0, "FC": 8.8, "EO": 0.0},
        "media_geral": 9.0,
        "total_faltas": 0.0
    },
    {
        "nome": "ANTONIO CRISTIANO DA SILVA ARAUJO",
        "notas": {"ARTE": 0.0, "BIOLOGIA": 7.0, "EDUCAÇÃO FÍSICA": 0.0, "FILOSOFIA": 6.5, "FÍSICA": 0.0, "GEOGRAFIA": 9.0, "HISTÓRIA": 1.0, "INGLÊS": 0.0, "LÍNGUA PORTUGUESA": 3.3, "MATEMÁTICA": 2.0, "QUÍMICA": 6.5, "SOCIOLOGIA": 1.0, "FC": 6.0, "EO": 0.0},
        "faltas": {"ARTE": 7.0, "BIOLOGIA": 1.0, "EDUCAÇÃO FÍSICA": 6.0, "FILOSOFIA": 5.0, "FÍSICA": 1.5, "GEOGRAFIA": 2.0, "HISTÓRIA": 4.8, "INGLÊS": 0.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 6.5, "QUÍMICA": 1.0, "SOCIOLOGIA": 0.0, "FC": 0.0, "EO": 0.0},
        "media_geral": 6.8,
        "total_faltas": 0.0
    },
    {
        "nome": "BEATRICI RANNA NEGREIROS DE SOUSA",
        "notas": {"ARTE": 8.0, "BIOLOGIA": 3.0, "EDUCAÇÃO FÍSICA": 4.5, "FILOSOFIA": 6.0, "FÍSICA": 10.0, "GEOGRAFIA": 4.0, "HISTÓRIA": 8.7, "INGLÊS": 3.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 5.6, "QUÍMICA": 10.0, "SOCIOLOGIA": 6.6, "FC": 2.0, "EO": 5.8},
        "faltas": {"ARTE": 4.0, "BIOLOGIA": 9.1, "EDUCAÇÃO FÍSICA": 3.0, "FILOSOFIA": 7.4, "FÍSICA": 15.0, "GEOGRAFIA": 1.8, "HISTÓRIA": 5.0, "INGLÊS": 5.2, "LÍNGUA PORTUGUESA": 2.0, "MATEMÁTICA": 8.0, "QUÍMICA": 7.0, "SOCIOLOGIA": 6.2, "FC": 2.0, "EO": 0.0},
        "media_geral": 7.1,
        "total_faltas": 0.0
    },
    {
        "nome": "CAUE RICHARD LIMA MORAIS",
        "notas": {"ARTE": 8.2, "BIOLOGIA": 1.0, "EDUCAÇÃO FÍSICA": 2.4, "FILOSOFIA": 0.0, "FÍSICA": 7.2, "GEOGRAFIA": 0.0, "HISTÓRIA": 4.0, "INGLÊS": 1.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 3.4, "QUÍMICA": 0.0, "SOCIOLOGIA": 5.2, "FC": 1.0, "EO": 1.4},
        "faltas": {"ARTE": 0.0, "BIOLOGIA": 4.8, "EDUCAÇÃO FÍSICA": 1.0, "FILOSOFIA": 3.0, "FÍSICA": 0.0, "GEOGRAFIA": 0.0, "HISTÓRIA": 2.9, "INGLÊS": 0.0, "LÍNGUA PORTUGUESA": 2.5, "MATEMÁTICA": 0.0, "QUÍMICA": 4.3, "SOCIOLOGIA": 0.0, "FC": 3.6, "EO": 0.0},
        "media_geral": 3.7,
        "total_faltas": 0.0
    },
    {
        "nome": "CLARA RAISSA DA SILVA SOUSA",
        "notas": {"ARTE": 9.3, "BIOLOGIA": 1.0, "EDUCAÇÃO FÍSICA": 6.3, "FILOSOFIA": 0.0, "FÍSICA": 10.0, "GEOGRAFIA": 0.0, "HISTÓRIA": 9.3, "INGLÊS": 1.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 6.3, "QUÍMICA": 0.0, "SOCIOLOGIA": 10.0, "FC": 2.0, "EO": 9.3},
        "faltas": {"ARTE": 1.0, "BIOLOGIA": 10.0, "EDUCAÇÃO FÍSICA": 1.0, "FILOSOFIA": 8.1, "FÍSICA": 2.0, "GEOGRAFIA": 5.8, "HISTÓRIA": 5.0, "INGLÊS": 5.3, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 9.3, "QUÍMICA": 0.0, "SOCIOLOGIA": 10.0, "FC": 0.0, "EO": 0.0},
        "media_geral": 8.4,
        "total_faltas": 0.0
    },
    {
        "nome": "FATIMA CRISTINA NOGUEIRA DE FARIAS",
        "notas": {"ARTE": 6.2, "BIOLOGIA": 10.0, "EDUCAÇÃO FÍSICA": 8.1, "FILOSOFIA": 14.0, "FÍSICA": 10.0, "GEOGRAFIA": 7.0, "HISTÓRIA": 9.2, "INGLÊS": 3.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 4.9, "QUÍMICA": 12.0, "SOCIOLOGIA": 6.0, "FC": 7.0, "EO": 7.1},
        "faltas": {"ARTE": 9.0, "BIOLOGIA": 5.6, "EDUCAÇÃO FÍSICA": 11.0, "FILOSOFIA": 9.1, "FÍSICA": 25.0, "GEOGRAFIA": 9.4, "HISTÓRIA": 21.0, "INGLÊS": 6.5, "LÍNGUA PORTUGUESA": 6.0, "MATEMÁTICA": 9.0, "QUÍMICA": 8.0, "SOCIOLOGIA": 6.8, "FC": 6.0, "EO": 0.0},
        "media_geral": 6.9,
        "total_faltas": 0.0
    },
    {
        "nome": "FRANCISCO ANDRE CARNEIRO NUNES",
        "notas": {"ARTE": 8.3, "BIOLOGIA": 0.0, "EDUCAÇÃO FÍSICA": 8.1, "FILOSOFIA": 2.0, "FÍSICA": 9.8, "GEOGRAFIA": 0.0, "HISTÓRIA": 7.9, "INGLÊS": 0.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 8.0, "QUÍMICA": 0.0, "SOCIOLOGIA": 8.3, "FC": 0.0, "EO": 9.5},
        "faltas": {"ARTE": 0.0, "BIOLOGIA": 8.7, "EDUCAÇÃO FÍSICA": 3.0, "FILOSOFIA": 8.3, "FÍSICA": 0.0, "GEOGRAFIA": 9.2, "HISTÓRIA": 0.0, "INGLÊS": 7.1, "LÍNGUA PORTUGUESA": 1.0, "MATEMÁTICA": 9.1, "QUÍMICA": 0.0, "SOCIOLOGIA": 8.0, "FC": 0.0, "EO": 0.0},
        "media_geral": 8.5,
        "total_faltas": 0.0
    },
    {
        "nome": "FRANCISCO BARROS COSTA",
        "notas": {"ARTE": 6.0, "BIOLOGIA": 5.0, "EDUCAÇÃO FÍSICA": 6.0, "FILOSOFIA": 4.0, "FÍSICA": 8.0, "GEOGRAFIA": 3.0, "HISTÓRIA": 6.0, "INGLÊS": 8.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 6.0, "QUÍMICA": 14.0, "SOCIOLOGIA": 6.0, "FC": 8.0, "EO": 6.0},
        "faltas": {"ARTE": 4.0, "BIOLOGIA": 6.0, "EDUCAÇÃO FÍSICA": 9.0, "FILOSOFIA": 6.0, "FÍSICA": 36.0, "GEOGRAFIA": 0.0, "HISTÓRIA": 7.2, "INGLÊS": 23.0, "LÍNGUA PORTUGUESA": 6.3, "MATEMÁTICA": 5.0, "QUÍMICA": 6.0, "SOCIOLOGIA": 17.0, "FC": 6.0, "EO": 8.0},
        "media_geral": 6.7,
        "total_faltas": 0.0
    },
    {
        "nome": "FRANCISCO JONAS PINHEIRO DE LIMA",
        "notas": {"ARTE": 4.2, "BIOLOGIA": 0.0, "EDUCAÇÃO FÍSICA": 5.4, "FILOSOFIA": 2.0, "FÍSICA": 8.7, "GEOGRAFIA": 1.0, "HISTÓRIA": 7.7, "INGLÊS": 2.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 5.0, "QUÍMICA": 2.0, "SOCIOLOGIA": 7.3, "FC": 0.0, "EO": 5.3},
        "faltas": {"ARTE": 1.0, "BIOLOGIA": 4.4, "EDUCAÇÃO FÍSICA": 0.0, "FILOSOFIA": 4.8, "FÍSICA": 5.0, "GEOGRAFIA": 6.1, "HISTÓRIA": 1.0, "INGLÊS": 5.4, "LÍNGUA PORTUGUESA": 1.0, "MATEMÁTICA": 9.2, "QUÍMICA": 3.0, "SOCIOLOGIA": 7.1, "FC": 0.0, "EO": 0.0},
        "media_geral": 6.2,
        "total_faltas": 0.0
    },
    {
        "nome": "FRANCISCO PEREIRA DA SILVA JUNIOR",
        "notas": {"ARTE": 7.1, "BIOLOGIA": 6.0, "EDUCAÇÃO FÍSICA": 6.9, "FILOSOFIA": 8.0, "FÍSICA": 10.0, "GEOGRAFIA": 4.0, "HISTÓRIA": 7.7, "INGLÊS": 2.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 7.1, "QUÍMICA": 3.0, "SOCIOLOGIA": 7.1, "FC": 5.0, "EO": 6.3},
        "faltas": {"ARTE": 6.0, "BIOLOGIA": 8.4, "EDUCAÇÃO FÍSICA": 7.0, "FILOSOFIA": 7.1, "FÍSICA": 9.0, "GEOGRAFIA": 7.2, "HISTÓRIA": 12.0, "INGLÊS": 7.3, "LÍNGUA PORTUGUESA": 4.0, "MATEMÁTICA": 8.9, "QUÍMICA": 3.0, "SOCIOLOGIA": 7.1, "FC": 5.0, "EO": 0.0},
        "media_geral": 7.6,
        "total_faltas": 0.0
    },
    {
        "nome": "FRANCISCO RYCHARLISON AQUINO GONCALVES",
        "notas": {"ARTE": 10.0, "BIOLOGIA": 0.0, "EDUCAÇÃO FÍSICA": 7.0, "FILOSOFIA": 0.0, "FÍSICA": 10.0, "GEOGRAFIA": 0.0, "HISTÓRIA": 10.0, "INGLÊS": 0.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 9.3, "QUÍMICA": 0.0, "SOCIOLOGIA": 8.8, "FC": 0.0, "EO": 8.7},
        "faltas": {"ARTE": 0.0, "BIOLOGIA": 10.0, "EDUCAÇÃO FÍSICA": 0.0, "FILOSOFIA": 7.6, "FÍSICA": 0.0, "GEOGRAFIA": 8.4, "HISTÓRIA": 0.0, "INGLÊS": 7.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 9.3, "QUÍMICA": 0.0, "SOCIOLOGIA": 9.9, "FC": 0.0, "EO": 0.0},
        "media_geral": 8.9,
        "total_faltas": 0.0
    },
    {
        "nome": "FRANCISCO WALLISSON PESSOA LOPES",
        "notas": {"ARTE": 8.3, "BIOLOGIA": 10.0, "EDUCAÇÃO FÍSICA": 7.4, "FILOSOFIA": 6.0, "FÍSICA": 9.1, "GEOGRAFIA": 3.0, "HISTÓRIA": 8.1, "INGLÊS": 6.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 7.0, "QUÍMICA": 11.0, "SOCIOLOGIA": 6.5, "FC": 8.0, "EO": 8.5},
        "faltas": {"ARTE": 3.0, "BIOLOGIA": 8.5, "EDUCAÇÃO FÍSICA": 3.0, "FILOSOFIA": 7.7, "FÍSICA": 11.0, "GEOGRAFIA": 5.2, "HISTÓRIA": 21.0, "INGLÊS": 6.3, "LÍNGUA PORTUGUESA": 3.0, "MATEMÁTICA": 9.0, "QUÍMICA": 8.0, "SOCIOLOGIA": 8.5, "FC": 2.0, "EO": 0.0},
        "media_geral": 7.9,
        "total_faltas": 0.0
    },
    {
        "nome": "ISABELA DE LIMA SILVEIRA",
        "notas": {"ARTE": 4.5, "BIOLOGIA": 3.0, "EDUCAÇÃO FÍSICA": 5.0, "FILOSOFIA": 0.0, "FÍSICA": 8.5, "GEOGRAFIA": 1.0, "HISTÓRIA": 8.1, "INGLÊS": 1.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 5.2, "QUÍMICA": 4.0, "SOCIOLOGIA": 8.9, "FC": 8.0, "EO": 9.0},
        "faltas": {"ARTE": 1.0, "BIOLOGIA": 6.7, "EDUCAÇÃO FÍSICA": 1.0, "FILOSOFIA": 6.8, "FÍSICA": 1.0, "GEOGRAFIA": 6.5, "HISTÓRIA": 7.0, "INGLÊS": 4.8, "LÍNGUA PORTUGUESA": 1.0, "MATEMÁTICA": 8.5, "QUÍMICA": 2.0, "SOCIOLOGIA": 8.0, "FC": 3.0, "EO": 0.0},
        "media_geral": 7.0,
        "total_faltas": 0.0
    },
    {
        "nome": "KAUAN FREITAS DE QUEIROZ",
        "notas": {"ARTE": 5.2, "BIOLOGIA": 6.0, "EDUCAÇÃO FÍSICA": 5.2, "FILOSOFIA": 8.0, "FÍSICA": 9.7, "GEOGRAFIA": 6.0, "HISTÓRIA": 7.6, "INGLÊS": 3.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 6.9, "QUÍMICA": 6.0, "SOCIOLOGIA": 6.0, "FC": 5.0, "EO": 8.0},
        "faltas": {"ARTE": 7.0, "BIOLOGIA": 4.6, "EDUCAÇÃO FÍSICA": 10.0, "FILOSOFIA": 5.5, "FÍSICA": 9.0, "GEOGRAFIA": 7.4, "HISTÓRIA": 15.0, "INGLÊS": 6.0, "LÍNGUA PORTUGUESA": 8.0, "MATEMÁTICA": 7.5, "QUÍMICA": 9.0, "SOCIOLOGIA": 8.8, "FC": 4.0, "EO": 0.0},
        "media_geral": 6.8,
        "total_faltas": 0.0
    },
    {
        "nome": "LAIS PINHEIRO BARBOSA",
        "notas": {"ARTE": 8.0, "BIOLOGIA": 0.0, "EDUCAÇÃO FÍSICA": 6.1, "FILOSOFIA": 0.0, "FÍSICA": 8.7, "GEOGRAFIA": 3.0, "HISTÓRIA": 8.5, "INGLÊS": 0.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 6.1, "QUÍMICA": 0.0, "SOCIOLOGIA": 7.3, "FC": 1.0, "EO": 6.6},
        "faltas": {"ARTE": 2.0, "BIOLOGIA": 6.1, "EDUCAÇÃO FÍSICA": 1.0, "FILOSOFIA": 6.6, "FÍSICA": 3.0, "GEOGRAFIA": 6.0, "HISTÓRIA": 2.0, "INGLÊS": 5.8, "LÍNGUA PORTUGUESA": 1.0, "MATEMÁTICA": 7.5, "QUÍMICA": 1.0, "SOCIOLOGIA": 8.8, "FC": 1.0, "EO": 0.0},
        "media_geral": 7.1,
        "total_faltas": 0.0
    },
    {
        "nome": "LARISSA ALVES BEZERRA",
        "notas": {"ARTE": 6.0, "BIOLOGIA": 5.0, "EDUCAÇÃO FÍSICA": 7.4, "FILOSOFIA": 2.0, "FÍSICA": 10.0, "GEOGRAFIA": 4.0, "HISTÓRIA": 8.4, "INGLÊS": 1.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 6.5, "QUÍMICA": 7.0, "SOCIOLOGIA": 8.0, "FC": 4.0, "EO": 5.5},
        "faltas": {"ARTE": 3.0, "BIOLOGIA": 8.5, "EDUCAÇÃO FÍSICA": 5.0, "FILOSOFIA": 8.8, "FÍSICA": 13.0, "GEOGRAFIA": 6.0, "HISTÓRIA": 13.0, "INGLÊS": 6.7, "LÍNGUA PORTUGUESA": 2.0, "MATEMÁTICA": 7.6, "QUÍMICA": 3.0, "SOCIOLOGIA": 6.6, "FC": 3.0, "EO": 0.0},
        "media_geral": 7.6,
        "total_faltas": 0.0
    },
    {
        "nome": "LUCAS COSTA DA SILVA",
        "notas": {"ARTE": 7.0, "BIOLOGIA": 0.0, "EDUCAÇÃO FÍSICA": 6.3, "FILOSOFIA": 2.0, "FÍSICA": 10.0, "GEOGRAFIA": 8.0, "HISTÓRIA": 10.0, "INGLÊS": 2.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 10.0, "QUÍMICA": 4.0, "SOCIOLOGIA": 9.1, "FC": 1.0, "EO": 8.1},
        "faltas": {"ARTE": 2.0, "BIOLOGIA": 8.0, "EDUCAÇÃO FÍSICA": 5.0, "FILOSOFIA": 8.2, "FÍSICA": 8.0, "GEOGRAFIA": 8.5, "HISTÓRIA": 4.0, "INGLÊS": 6.5, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 7.0, "QUÍMICA": 3.0, "SOCIOLOGIA": 8.7, "FC": 1.0, "EO": 0.0},
        "media_geral": 8.3,
        "total_faltas": 0.0
    },
    {
        "nome": "MARIA EDUARDA BESSA DA SILVA",
        "notas": {"ARTE": 8.3, "BIOLOGIA": 1.0, "EDUCAÇÃO FÍSICA": 7.0, "FILOSOFIA": 0.0, "FÍSICA": 10.0, "GEOGRAFIA": 1.0, "HISTÓRIA": 7.7, "INGLÊS": 0.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 7.0, "QUÍMICA": 0.0, "SOCIOLOGIA": 8.5, "FC": 0.0, "EO": 5.9},
        "faltas": {"ARTE": 1.0, "BIOLOGIA": 10.0, "EDUCAÇÃO FÍSICA": 2.0, "FILOSOFIA": 7.1, "FÍSICA": 0.0, "GEOGRAFIA": 5.9, "HISTÓRIA": 1.0, "INGLÊS": 4.8, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 10.0, "QUÍMICA": 0.0, "SOCIOLOGIA": 8.7, "FC": 0.0, "EO": 0.0},
        "media_geral": 7.8,
        "total_faltas": 0.0
    },
    {
        "nome": "MARIA ISABELLA CAVALCANTE DE LIMA",
        "notas": {"ARTE": 6.5, "BIOLOGIA": 3.0, "EDUCAÇÃO FÍSICA": 4.7, "FILOSOFIA": 6.0, "FÍSICA": 9.5, "GEOGRAFIA": 4.0, "HISTÓRIA": 8.5, "INGLÊS": 0.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 4.7, "QUÍMICA": 2.0, "SOCIOLOGIA": 9.0, "FC": 5.0, "EO": 4.1},
        "faltas": {"ARTE": 6.0, "BIOLOGIA": 6.7, "EDUCAÇÃO FÍSICA": 6.0, "FILOSOFIA": 8.0, "FÍSICA": 6.0, "GEOGRAFIA": 6.3, "HISTÓRIA": 9.0, "INGLÊS": 4.3, "LÍNGUA PORTUGUESA": 2.0, "MATEMÁTICA": 6.0, "QUÍMICA": 1.0, "SOCIOLOGIA": 8.0, "FC": 2.0, "EO": 0.0},
        "media_geral": 6.6,
        "total_faltas": 0.0
    }
]

# Dados extraídos da segunda página
alunos_pagina2 = [
    {
        "nome": "MARIA YASMIN FERREIRA ALVES",
        "notas": {"ARTE": 4.7, "BIOLOGIA": 10.0, "EDUCAÇÃO FÍSICA": 1.9, "FILOSOFIA": 8.0, "FÍSICA": 9.7, "GEOGRAFIA": 8.0, "HISTÓRIA": 6.5, "INGLÊS": 5.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 6.1, "QUÍMICA": 2.0, "SOCIOLOGIA": 7.9, "FC": 9.0, "EO": 5.9},
        "faltas": {"ARTE": 8.0, "BIOLOGIA": 7.3, "EDUCAÇÃO FÍSICA": 6.0, "FILOSOFIA": 5.8, "FÍSICA": 13.0, "GEOGRAFIA": 0.2, "HISTÓRIA": 21.0, "INGLÊS": 4.8, "LÍNGUA PORTUGUESA": 9.0, "MATEMÁTICA": 8.5, "QUÍMICA": 4.0, "SOCIOLOGIA": 7.2, "FC": 7.0, "EO": 0.0},
        "media_geral": 6.4,
        "total_faltas": 0.0
    },
    {
        "nome": "MARIANA FERNANDES LEITE",
        "notas": {"ARTE": 9.0, "BIOLOGIA": 0.0, "EDUCAÇÃO FÍSICA": 6.3, "FILOSOFIA": 0.0, "FÍSICA": 10.0, "GEOGRAFIA": 0.0, "HISTÓRIA": 8.3, "INGLÊS": 1.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 7.5, "QUÍMICA": 0.0, "SOCIOLOGIA": 9.7, "FC": 0.0, "EO": 8.3},
        "faltas": {"ARTE": 1.0, "BIOLOGIA": 10.0, "EDUCAÇÃO FÍSICA": 0.0, "FILOSOFIA": 7.7, "FÍSICA": 0.0, "GEOGRAFIA": 7.0, "HISTÓRIA": 0.0, "INGLÊS": 7.5, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 9.8, "QUÍMICA": 0.0, "SOCIOLOGIA": 9.5, "FC": 0.0, "EO": 0.0},
        "media_geral": 8.5,
        "total_faltas": 0.0
    },
    {
        "nome": "MARIANA MARTINS NEGREIROS",
        "notas": {"ARTE": 5.8, "BIOLOGIA": 2.0, "EDUCAÇÃO FÍSICA": 6.6, "FILOSOFIA": 4.0, "FÍSICA": 9.6, "GEOGRAFIA": 2.0, "HISTÓRIA": 7.2, "INGLÊS": 3.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 6.2, "QUÍMICA": 4.0, "SOCIOLOGIA": 8.4, "FC": 2.0, "EO": 5.8},
        "faltas": {"ARTE": 1.0, "BIOLOGIA": 7.1, "EDUCAÇÃO FÍSICA": 4.0, "FILOSOFIA": 5.1, "FÍSICA": 8.0, "GEOGRAFIA": 7.1, "HISTÓRIA": 4.0, "INGLÊS": 6.2, "LÍNGUA PORTUGUESA": 3.0, "MATEMÁTICA": 6.8, "QUÍMICA": 6.0, "SOCIOLOGIA": 8.4, "FC": 4.0, "EO": 0.0},
        "media_geral": 6.9,
        "total_faltas": 0.0
    },
    {
        "nome": "MARIANE PEREIRA DA SILVA",
        "notas": {"ARTE": 8.9, "BIOLOGIA": 2.0, "EDUCAÇÃO FÍSICA": 6.2, "FILOSOFIA": 2.0, "FÍSICA": 10.0, "GEOGRAFIA": 4.0, "HISTÓRIA": 7.5, "INGLÊS": 2.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 6.2, "QUÍMICA": 2.0, "SOCIOLOGIA": 8.8, "FC": 2.0, "EO": 8.1},
        "faltas": {"ARTE": 2.0, "BIOLOGIA": 8.8, "EDUCAÇÃO FÍSICA": 3.0, "FILOSOFIA": 8.6, "FÍSICA": 5.0, "GEOGRAFIA": 4.5, "HISTÓRIA": 6.0, "INGLÊS": 4.6, "LÍNGUA PORTUGUESA": 2.0, "MATEMÁTICA": 7.7, "QUÍMICA": 2.0, "SOCIOLOGIA": 10.0, "FC": 1.0, "EO": 0.0},
        "media_geral": 7.7,
        "total_faltas": 0.0
    },
    {
        "nome": "NICACIO VICTOR BESSA",
        "notas": {"ARTE": 4.7, "BIOLOGIA": 0.0, "EDUCAÇÃO FÍSICA": 5.0, "FILOSOFIA": 4.0, "FÍSICA": 9.2, "GEOGRAFIA": 2.0, "HISTÓRIA": 6.1, "INGLÊS": 2.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 5.6, "QUÍMICA": 0.0, "SOCIOLOGIA": 7.4, "FC": 0.0, "EO": 4.1},
        "faltas": {"ARTE": 1.0, "BIOLOGIA": 4.7, "EDUCAÇÃO FÍSICA": 0.0, "FILOSOFIA": 6.5, "FÍSICA": 1.0, "GEOGRAFIA": 2.0, "HISTÓRIA": 2.0, "INGLÊS": 5.3, "LÍNGUA PORTUGUESA": 1.0, "MATEMÁTICA": 2.5, "QUÍMICA": 6.0, "SOCIOLOGIA": 4.0, "FC": 0.0, "EO": 0.0},
        "media_geral": 5.1,
        "total_faltas": 0.0
    },
    {
        "nome": "NILDSON MOURA DA SILVA",
        "notas": {"ARTE": 5.7, "BIOLOGIA": 7.0, "EDUCAÇÃO FÍSICA": 5.5, "FILOSOFIA": 6.0, "FÍSICA": 9.5, "GEOGRAFIA": 5.0, "HISTÓRIA": 6.0, "INGLÊS": 6.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 5.7, "QUÍMICA": 14.0, "SOCIOLOGIA": 6.7, "FC": 8.0, "EO": 5.7},
        "faltas": {"ARTE": 6.0, "BIOLOGIA": 4.8, "EDUCAÇÃO FÍSICA": 12.0, "FILOSOFIA": 5.8, "FÍSICA": 19.0, "GEOGRAFIA": 0.2, "HISTÓRIA": 19.0, "INGLÊS": 4.9, "LÍNGUA PORTUGUESA": 4.0, "MATEMÁTICA": 6.6, "QUÍMICA": 10.0, "SOCIOLOGIA": 7.0, "FC": 8.0, "EO": 0.0},
        "media_geral": 6.3,
        "total_faltas": 0.0
    },
    {
        "nome": "PEDRO HENRIQUE DA SILVA PEREIRA",
        "notas": {"ARTE": 0.0, "BIOLOGIA": 0.0, "EDUCAÇÃO FÍSICA": 0.0, "FILOSOFIA": 0.0, "FÍSICA": 0.0, "GEOGRAFIA": 0.0, "HISTÓRIA": 0.0, "INGLÊS": 0.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 0.0, "QUÍMICA": 0.0, "SOCIOLOGIA": 0.0, "FC": 0.0, "EO": 0.0},
        "faltas": {"ARTE": 0.0, "BIOLOGIA": 0.0, "EDUCAÇÃO FÍSICA": 0.0, "FILOSOFIA": 0.0, "FÍSICA": 0.0, "GEOGRAFIA": 0.0, "HISTÓRIA": 0.0, "INGLÊS": 0.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 0.0, "QUÍMICA": 0.0, "SOCIOLOGIA": 0.0, "FC": 0.0, "EO": 0.0},
        "media_geral": 0.0,
        "total_faltas": 0.0
    },
    {
        "nome": "PHABIO GABRIEL DE SOUZA CIPRIANO",
        "notas": {"ARTE": 6.2, "BIOLOGIA": 1.0, "EDUCAÇÃO FÍSICA": 8.0, "FILOSOFIA": 0.0, "FÍSICA": 10.0, "GEOGRAFIA": 1.0, "HISTÓRIA": 10.0, "INGLÊS": 2.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 7.8, "QUÍMICA": 4.0, "SOCIOLOGIA": 7.6, "FC": 1.0, "EO": 6.2},
        "faltas": {"ARTE": 1.0, "BIOLOGIA": 6.0, "EDUCAÇÃO FÍSICA": 1.0, "FILOSOFIA": 8.5, "FÍSICA": 11.0, "GEOGRAFIA": 8.3, "HISTÓRIA": 8.0, "INGLÊS": 5.5, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 9.8, "QUÍMICA": 3.0, "SOCIOLOGIA": 7.6, "FC": 0.0, "EO": 0.0},
        "media_geral": 7.4,
        "total_faltas": 0.0
    },
    {
        "nome": "SARA ALVES",
        "notas": {"ARTE": 8.5, "BIOLOGIA": 1.0, "EDUCAÇÃO FÍSICA": 6.7, "FILOSOFIA": 2.0, "FÍSICA": 10.0, "GEOGRAFIA": 2.0, "HISTÓRIA": 10.0, "INGLÊS": 0.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 6.7, "QUÍMICA": 0.0, "SOCIOLOGIA": 10.0, "FC": 0.0, "EO": 9.3},
        "faltas": {"ARTE": 1.0, "BIOLOGIA": 9.8, "EDUCAÇÃO FÍSICA": 1.0, "FILOSOFIA": 9.8, "FÍSICA": 0.0, "GEOGRAFIA": 6.1, "HISTÓRIA": 0.0, "INGLÊS": 5.8, "LÍNGUA PORTUGUESA": 3.0, "MATEMÁTICA": 9.8, "QUÍMICA": 4.0, "SOCIOLOGIA": 10.0, "FC": 1.0, "EO": 0.0},
        "media_geral": 8.7,
        "total_faltas": 0.0
    },
    {
        "nome": "SUZY VITORIA DOS SANTOS DA SILVA",
        "notas": {"ARTE": 3.5, "BIOLOGIA": 3.0, "EDUCAÇÃO FÍSICA": 5.0, "FILOSOFIA": 0.0, "FÍSICA": 7.8, "GEOGRAFIA": 3.0, "HISTÓRIA": 4.6, "INGLÊS": 2.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 5.0, "QUÍMICA": 0.0, "SOCIOLOGIA": 6.2, "FC": 3.0, "EO": 6.0},
        "faltas": {"ARTE": 2.0, "BIOLOGIA": 6.6, "EDUCAÇÃO FÍSICA": 2.0, "FILOSOFIA": 5.8, "FÍSICA": 3.0, "GEOGRAFIA": 3.7, "HISTÓRIA": 8.0, "INGLÊS": 5.3, "LÍNGUA PORTUGUESA": 1.0, "MATEMÁTICA": 7.8, "QUÍMICA": 1.0, "SOCIOLOGIA": 7.3, "FC": 1.0, "EO": 0.0},
        "media_geral": 5.7,
        "total_faltas": 0.0
    },
    {
        "nome": "THAIS ALBUQUERQUE PAULINO",
        "notas": {"ARTE": 6.8, "BIOLOGIA": 4.0, "EDUCAÇÃO FÍSICA": 7.3, "FILOSOFIA": 6.0, "FÍSICA": 9.0, "GEOGRAFIA": 2.0, "HISTÓRIA": 4.2, "INGLÊS": 1.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 3.8, "QUÍMICA": 8.0, "SOCIOLOGIA": 7.3, "FC": 5.0, "EO": 4.9},
        "faltas": {"ARTE": 3.0, "BIOLOGIA": 5.2, "EDUCAÇÃO FÍSICA": 4.0, "FILOSOFIA": 6.6, "FÍSICA": 12.0, "GEOGRAFIA": 1.5, "HISTÓRIA": 13.0, "INGLÊS": 4.8, "LÍNGUA PORTUGUESA": 5.0, "MATEMÁTICA": 7.5, "QUÍMICA": 8.0, "SOCIOLOGIA": 8.6, "FC": 4.0, "EO": 0.0},
        "media_geral": 6.2,
        "total_faltas": 0.0
    },
    {
        "nome": "THAMIRES CARVALHO SANTOS",
        "notas": {"ARTE": 7.5, "BIOLOGIA": 1.0, "EDUCAÇÃO FÍSICA": 8.0, "FILOSOFIA": 0.0, "FÍSICA": 9.0, "GEOGRAFIA": 2.0, "HISTÓRIA": 8.0, "INGLÊS": 0.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 10.0, "QUÍMICA": 0.0, "SOCIOLOGIA": 6.5, "FC": 1.0, "EO": 9.5},
        "faltas": {"ARTE": 2.0, "BIOLOGIA": 8.5, "EDUCAÇÃO FÍSICA": 2.0, "FILOSOFIA": 9.0, "FÍSICA": 2.0, "GEOGRAFIA": 8.1, "HISTÓRIA": 0.0, "INGLÊS": 9.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 0.0, "QUÍMICA": 0.0, "SOCIOLOGIA": 9.0, "FC": 0.0, "EO": 0.0},
        "media_geral": 8.5,
        "total_faltas": 0.0
    },
    {
        "nome": "VITORIA TAUANY NUNES BEZERRA",
        "notas": {"ARTE": 7.2, "BIOLOGIA": 7.0, "EDUCAÇÃO FÍSICA": 6.6, "FILOSOFIA": 8.0, "FÍSICA": 9.5, "GEOGRAFIA": 5.0, "HISTÓRIA": 6.0, "INGLÊS": 3.0, "LÍNGUA PORTUGUESA": 0.0, "MATEMÁTICA": 5.4, "QUÍMICA": 9.0, "SOCIOLOGIA": 6.1, "FC": 5.0, "EO": 5.4},
        "faltas": {"ARTE": 6.0, "BIOLOGIA": 9.5, "EDUCAÇÃO FÍSICA": 8.0, "FILOSOFIA": 6.3, "FÍSICA": 13.0, "GEOGRAFIA": 6.7, "HISTÓRIA": 17.0, "INGLÊS": 6.6, "LÍNGUA PORTUGUESA": 5.0, "MATEMÁTICA": 7.5, "QUÍMICA": 6.0, "SOCIOLOGIA": 6.0, "FC": 2.0, "EO": 0.0},
        "media_geral": 6.8,
        "total_faltas": 0.0
    }
]

# Combinar todos os alunos
todos_alunos = alunos_pagina1 + alunos_pagina2

# Criar estrutura de dados completa
dados_completos = {
    "escola": "EEM VIRGÍLIO CORREIA LIMA",
    "turma": "2ª Série | Ensino Médio | Regular | Tarde | D",
    "diretor": "FRANCISCO ALEX DE LIMA AQUINO",
    "ano_letivo": 2025,
    "periodo": 2,
    "disciplinas": disciplinas,
    "alunos": todos_alunos
}

# Salvar em JSON
with open('/home/ubuntu/dados_alunos_periodo2.json', 'w', encoding='utf-8') as f:
    json.dump(dados_completos, f, ensure_ascii=False, indent=2)

print("Dados extraídos com sucesso!")
print(f"Total de alunos: {len(todos_alunos)}")
print(f"Disciplinas: {len(disciplinas)}")
