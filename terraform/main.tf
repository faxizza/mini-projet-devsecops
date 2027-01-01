terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 4.0"
    }
  }

  backend "local" {}
}

resource "docker_container" "app" {
  name    = var.nom
  image   = var.image
  restart = "unless-stopped"

  ports {
    internal = 8000
    external = var.port
    ip       = "127.0.0.1"
  }

  env           = ["APP_VERSION=${var.version_app}"]
  user          = "10001"
  privileged    = false
  read_only     = true
  tmpfs         = { "/tmp" = "rw,noexec,nosuid" }
  security_opts = ["no-new-privileges:true"]

  capabilities {
    drop = ["ALL"]
  }
}
