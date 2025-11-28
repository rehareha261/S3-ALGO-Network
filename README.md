# Système de Cache DNS Distribué

## Objectif
Implémenter un système de cache DNS distribué où les serveurs peuvent stocker temporairement les résolutions de domaines pour réduire les temps de requête et optimiser les chemins d'accès réseau.

## Exigences
1. **Cache DNS Distribué**:
   - Les serveurs doivent stocker temporairement les informations DNS.
   - Les caches doivent être synchronisés entre les serveurs pour assurer une mise à jour efficace.

2. **Historique des Modifications**:
   - Consigner toutes les actions telles que l'ajout/suppression de serveurs dans un fichier log avec un horodatage précis.

## Conception de Système
### Cache DNS
- Utiliser des structures de données efficaces comme des dictionnaires pour stocker les résolutions.
- Mettre en place des mécanismes pour l'expiration et la mise à jour des entrées DNS.

### Distribution entre Serveurs
- Implémenter des protocoles de synchronisation pour partager et mettre à jour les entrées DNS.

## Sécurité et Considérations de Performance
- Assurer la sécurité des données échangées entre les serveurs cache.
- Minimiser la latence en optimisant les algorithmes de recherche dans le cache.