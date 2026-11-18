# Diagrama de classes e serviços

Este diagrama descreve a implementação atual. `User` é o modelo de autenticação fornecido pelo Django; o projeto não redefine `AUTH_USER_MODEL`. `UserProfile` é o modelo próprio da aplicação, ligado um a um à conta, e guarda o nome completo e o perfil escolhido.

## Diagrama de classes

```mermaid
classDiagram
    class User {
        Django auth model
        +id
        +username
        +password
    }

    class UserProfile {
        +id
        +full_name
        +work_profile
    }

    class Movement {
        +id
        +kind
        +description
        +amount
        +date
        +created_at
    }

    class ReserveContribution {
        +id
        +amount
        +date
        +created_at
    }

    class SignUpForm {
        +full_name
        +username
        +work_profile
        +password1
        +password2
    }

    class UserProfileForm {
        +full_name
        +work_profile
    }

    class MovementForm {
        +kind
        +description
        +amount
    }

    class ReserveContributionForm {
        +amount
    }

    class AccountService {
        +create_account(user, full_name, work_profile)$
    }

    class FinanceService {
        +record_movement(user, movement)$
        +record_reserve_contribution(user, contribution)$
        +dashboard_data(user, today)$
        +profile_settings(profile)$
    }

    class LearningTrailCatalog {
        Static content in caixa.trilhas
        +list_trails()
    }

    class BrowserSession {
        +learning_trail_step
    }

    User "1" --> "1" UserProfile : perfil financeiro
    User "1" --> "0..*" Movement : possui
    User "1" --> "0..*" ReserveContribution : possui

    SignUpForm ..> AccountService : cria conta
    UserProfileForm ..> UserProfile : atualiza
    MovementForm ..> Movement : valida dados
    ReserveContributionForm ..> ReserveContribution : valida dados

    AccountService ..> User : persiste
    AccountService ..> UserProfile : cria
    FinanceService ..> Movement : registra e consulta
    FinanceService ..> ReserveContribution : registra e consulta
    FinanceService ..> UserProfile : adapta exemplos ao perfil
    LearningTrailCatalog ..> User : conteúdo educativo aberto
    BrowserSession ..> LearningTrailCatalog : progresso temporário
```

`full_name` fica em `UserProfile`; o `User` do Django fornece o nome de usuário e o armazenamento seguro da senha. A tela de cadastro pede os dois dados separadamente: nome completo e nome de usuário.

## Diagrama de serviços e fluxo

```mermaid
flowchart TD
    Browser[Navegador]
    Views[Views Django]
    Forms[Forms e validação]
    Account[AccountService]
    Finance[FinanceService]
    Trails[Catálogo de trilhas]
    Session[(Sessão do navegador)]
    Auth[(Django User)]
    Profile[(UserProfile)]
    Movements[(Movement)]
    Reserve[(ReserveContribution)]

    Browser -->|Cadastro ou edição| Views
    Views --> Forms
    Forms -->|dados válidos| Account
    Account --> Auth
    Account --> Profile

    Browser -->|Login| Views
    Views --> Auth
    Auth -->|sessão autenticada| Browser

    Browser -->|Caixa diário ou caixinha| Views
    Views --> Forms
    Forms -->|lançamento validado| Finance
    Finance --> Movements
    Finance --> Reserve
    Views -->|resumo do dia e perfil| Finance
    Finance --> Auth
    Finance --> Profile
    Finance --> Movements
    Finance --> Reserve
    Finance -->|dados apenas da conta autenticada| Views
    Views --> Browser

    Browser -->|Acessa trilhas públicas| Views
    Views --> Trails
    Trails -->|lições e fontes educativas| Views
    Views -->|etapa atual| Session
    Session -->|retoma percurso| Views
    Views --> Browser
```

### Responsabilidades

- **Models:** representam os dados e relacionamentos persistidos.
- **Forms:** validam os dados recebidos antes de qualquer gravação.
- **Views:** coordenam autenticação, formulários, serviços, mensagens e resposta HTTP.
- **`AccountService`:** cria a conta e seu perfil dentro de uma transação atômica.
- **`FinanceService`:** associa lançamentos e reservas à conta autenticada, calcula os totais do painel e fornece textos adequados ao perfil.
- **Catálogo `caixa/trilhas.py`:** fornece conteúdo educativo público e referências externas para a página de trilhas.
- **Sessão do navegador:** mantém temporariamente a etapa atual da trilha; o progresso ainda não é salvo como dado permanente da conta.
- **Templates e CSS:** apresentam o fluxo e o conteúdo em uma interface mobile-first.

### Relações e privacidade

- Um `User` tem um `UserProfile`; a exclusão da conta exclui o perfil associado.
- Cada movimento e contribuição pertence a uma conta; as consultas do painel filtram pelo usuário autenticado.
- Movimento e reserva antigos sem usuário associado não são exibidos em nenhum painel.
- O perfil profissional orienta os exemplos da gestão de caixa; as futuras trilhas educativas permanecem voltadas à comunidade em geral.
