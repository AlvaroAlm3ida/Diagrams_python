from diagrams import Diagram

# Importa os Elementos do modelo C4 da biblioteca diagrams
# Person: Represente uma pessoa ou usuário
# Container: Represente um contêiner de software (aplicação, banco de dados, etc.)
# Database: Represente um banco de dados
# SystemBoundary: Represente o limite de um sistema
# Relationship: Represente um relacionamento entre elementos
from diagrams.c4 import Person, Container, Database, SystemBoundary, Relationship

# With cria a caixinha no contexto
with Diagram("C4 - Internet Banking com Mobile e Notificações", filename="/app/output/C4-Internet_Banking_com_Mobile.png", show=False,  direction="TB"):
    customer = Person("Cliente", "Usuário do banco via Web e Mobile")
    customer2 = Person("Cliente", "Usuário do banco via Web e Mobile")

    with SystemBoundary("Internet Banking System"):
        webapp = Container(
            "Web Application",
            "Java Spring MVC",
            "Interface web para clientes"
        )

        api = Container(
            "API Application",
            "Java REST API",
            "Fornece endpoints JSON"
        )

        database = Database(
            "Database",
            "Oracle",
            "Armazena dados dos clientes"
        )

        database2 = Database(
            "Database2",
            "Oracle",
            "Armazena dados dos clientes"
       )

        notification_service = Container(
            "Notification Service",
            "Node.js",
            "Envia emails e notificações push"
        )


        sms_notification_service = Container(
            "SMS Notification Service",
            "Node.js",
            "Envia SMS e notificações push"
        )



    mobileapp = Container(
        "Mobile App",
        "Flutter",
        "Aplicativo móvel para clientes"
    )

    customer >> Relationship("Usa Web") >> webapp
    customer >> Relationship("Usa Mobile") >> mobileapp

    webapp >> Relationship("Consome API TCP/443") >> api
    mobileapp >> Relationship("Consome API") >> api

    api >> Relationship("Armazena dados") >> database
    api >> Relationship("Armazena dados") >> database2
    api >> Relationship("Aciona notificações") >> notification_service
    api >> Relationship("Aciona notificações") >> sms_notification_service
