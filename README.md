# Système de Cache DNS Distribué

## Objectif
Le système de cache DNS distribué a pour but de réduire le temps de requête et d'optimiser les chemins d'accès à travers le stockage temporaire des résolutions de domaines. Cela permet d'améliorer l'efficacité du réseau et de diminuer la charge sur les DNS principaux.

## Architecture
Le système repose sur une architecture distribuée où chaque serveur peut agir comme un cache DNS. Voici les principaux composants :

1. **Serveurs DNS Cache**:
   - Chaque serveur peut stocker temporairement les résolutions de domaine.
   - Ils communiquent entre eux pour partager des informations sur les résolutions fréquentes.
   - Utilisation de structures de données efficaces pour le stockage et la récupération rapide.

2. **Répartition de Charge**:
   - Les requêtes sont réparties entre les serveurs DNS disponibles pour équilibrer la charge du réseau.

3. **Propagation et Expiration des Données**:
   - Les résolutions stockées ont une période de validité après laquelle elles sont automatiquement supprimées pour garantir la précision.

## Comportement
- Lorsqu'une résolution de domaine est demandée, le serveur consulte d'abord son cache local.
- Si la résolution n'est pas trouvée ou a expiré, elle est demandée à un autre serveur ou à un DNS primaire.

## Dépendances
Le système utilise `networkx` pour représenter le réseau des serveurs et gérer leurs connexions et interactions.

## Tests
Des tests unitaires, d'intégration, de charge et de stress sont mis en place pour s'assurer du bon fonctionnement du système sous différentes conditions.

## À Venir
Les prochaines étapes consistent à implémenter le système et à effectuer des tests exhaustifs pour assurer sa robustesse.