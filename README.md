# Système de Cache DNS Distribué

## Objectif
Le but est d'implémenter un système de cache DNS distribué qui permet aux serveurs de stocker temporairement les résolutions de domaines pour réduire les temps de requête et optimiser les chemins d'accès.

## Architecture
Le système est conçu pour fonctionner dans un environnement de réseau distribué où chaque serveur peut agir comme un nœud de cache DNS.

### Composants Clés
- **Network**: Représente le réseau de serveurs.
- **Computer (Server)**: Représente une machine qui peut stocker les entrées de cache DNS.
- **DNS Cache**: Composant responsable du stockage temporaire des résolutions de domaine.

### Interactions
1. **Ajout d'une entrée DNS**: Quand un serveur reçoit une requête DNS, il vérifie d'abord son cache.
2. **Expiration d'une entrée**: Les entrées de cache ont une durée de vie. Elles doivent être rafraîchies après expiration.
3. **Mise à jour du cache**: Lorsqu'une entrée change ou expire, le cache est mis à jour par de nouvelles requêtes au serveur DNS.

## Exigences Fonctionnelles
1. **Résolution de noms rapide**: Réduire les temps de latence de la résolution DNS.
2. **Actualisation automatique**: Assurer que les entrées ne sont pas obsolètes grâce à un mécanisme d'expiration.
3. **Petite taille de cache**: Éviter d'utiliser trop de mémoire pour le stockage.

## Critères de Validation
- Résolution DNS rapide et précise dans les tests de performances.
- Mise à jour automatique des entrées obsolètes ou expirées.
- Intégration fluide avec le réseau existant sans interruption.

Cette documentation doit être utilisée pour guider le développement et la validation de la fonctionnalité de cache DNS distribué.