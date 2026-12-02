pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                echo 'Etapa 1: Descargando y preparando el entorno del proyecto...'
                checkout scm
                sh 'ls -la'
            }
        }
        stage('Test') {
            steps {
                echo 'Etapa 2: Verificando versiones de herramientas en el servidor CI...'
                sh '''
                    python3 --version
                    mvn -version
                    chromium --version
                '''
            }
        }
        stage('Notify') {
            steps {
                echo 'Etapa 3: Notificando resultado preliminar exitoso.'
            }
        }
    }

    post {
        success {
            echo 'El Pipeline básico finalizó correctamente.'
        }
        failure {
            echo 'Ocurrió un fallo durante la ejecución del Pipeline.'
        }
    }
}
