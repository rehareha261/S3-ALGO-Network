# Système de Cache DNS Distribué

## Introduction
Un système de cache DNS distribué permet de stocker temporairement les résolutions de domaines à différents points du réseau, réduisant ainsi les temps de requête et optimisant les chemins d'accès.

## Conception
- **Architecture** : Utilisation d'une architecture en réseau où chaque serveur peut agir comme un nœud pour le cache DNS.
- **Composants** :
  - **Serveur** : Gère le cache DNS et traite les requêtes pour les résolutions de domaines.
  - **Client** : Envoie des requêtes DNS.
  - **Réseau** : Connecte les serveurs et les clients.
- **Flux de données** :
  - Lorsqu'une requête DNS est faite par un client, si le serveur local possède la résolution en cache, il la renvoie immédiatement.
  - Sinon, il interroge le réseau pour obtenir la réponse, puis la stocke en cache pour des requêtes futures.

## Fonctionnalités clés
- **Stockage temporaire** : Les entrées de cache expirent après une certaine durée pour s'assurer de leur fraîcheur.
- **Journalisation** : Historique des modifications du réseau enregistré dans un fichier log avec horodatage.
- **Gestion des serveurs** : Capacité d'ajout, de suppression et de mise à jour des connexions entre serveurs.