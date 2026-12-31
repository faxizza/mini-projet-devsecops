variable "image" {
  type = string
}

variable "nom" {
  type    = string
  default = "flask-staging"
}

variable "port" {
  type    = number
  default = 8081
}

variable "version_app" {
  type    = string
  default = "dev"
}
