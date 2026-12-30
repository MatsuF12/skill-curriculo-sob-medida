% curriculo.cls
% Uma coluna, compacto, sem gráficos: legível por sistemas de triagem (ATS).
% Adaptado do "Jake's Resume", de Jake Gutierrez (licença MIT),
% https://github.com/jakegut/resume, por sua vez baseado em sb2nov/resume.
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{curriculo}[2026/12/30 Curriculo de uma coluna]
\LoadClass[letterpaper,11pt]{article}

% cmap vem antes de fontenc: sem ele, copiar "fi"/"fl" do PDF sai errado.
\RequirePackage{cmap}
\RequirePackage[T1]{fontenc}
\RequirePackage[utf8]{inputenc}
% Fontes vetoriais; sem lmodern, o TinyTeX usa fontes bitmap.
\RequirePackage{lmodern}
\RequirePackage[letterpaper,top=0.5in,bottom=0.5in,left=0.6in,right=0.6in]{geometry}
\RequirePackage{enumitem}
\RequirePackage{titlesec}
\RequirePackage{fancyhdr}
\RequirePackage[hidelinks]{hyperref}

\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}
\urlstyle{same}
\raggedbottom
\raggedright
\setlength{\tabcolsep}{0in}
\setcounter{secnumdepth}{0}

\titleformat{\section}{\vspace{-4pt}\raggedright\large\bfseries}{}{0em}{}[\titlerule\vspace{-5pt}]

% \cabecalho{nome}{linha de contato}
\newcommand{\cabecalho}[2]{%
  \begin{center}
    {\Huge\bfseries #1}\\ \vspace{3pt}
    \small #2
  \end{center}}

% Lista de empregos/cursos e lista de itens dentro de cada um
\newenvironment{blocos}{\begin{itemize}[leftmargin=0in,label={}]}{\end{itemize}}
\newenvironment{itens}{\begin{itemize}[leftmargin=0.18in,itemsep=0pt,topsep=2pt,parsep=0pt,label=\textbullet]}{\end{itemize}\vspace{2pt}}

% \bloco{cargo ou curso}{empresa ou escola}{período}{local}
\newcommand{\bloco}[4]{%
  \item
  \begin{tabular*}{\linewidth}[t]{l@{\extracolsep{\fill}}r}
    \textbf{#1} & #3\\
    \textit{\small #2} & \textit{\small #4}\\
  \end{tabular*}\vspace{-4pt}}
