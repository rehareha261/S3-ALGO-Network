# Network Management System

Ce projet gère un réseau d'ordinateurs et permet diverses opérations telles que l'ajout, la suppression de connexions, et maintenant le calcul du nombre de sauts entre deux ordinateurs dans le réseau.

## Fonctionnalité de calcul des sauts

La méthode `calculate_hops(start_computer, end_computer)` est utilisée pour calculer le nombre de sauts (hops) entre deux ordinateurs du réseau. Elle utilise la bibliothèque `networkx` pour déterminer le plus court chemin entre deux nœuds et renvoie le nombre de liens (hops) qui doivent être traversés.

### Exemple d'utilisation