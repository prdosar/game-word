# GameWord
Prototype fonctionnel Node.js 22 sans dépendances npm, HTML/CSS/JS, HTTP + Server-Sent Events. Parties en mémoire (perdues au redémarrage), 2–6 joueurs, solo, local, invitations. Pas de compte, classement, PWA, Redis, PostgreSQL ni SignalR. Une seule instance serveur. Ne pas considérer comme production durcie.

## Démarrage
`docker compose up -d --build` puis `docker compose logs -f dictionary` : le premier import peut être long. Ouvrir http://localhost:8090. Les sources Kaikki sont des extractions du Wiktionnaire (https://kaikki.org/), données sous licences indiquées par la source, notamment CC BY-SA ; conserver attribution et vérifier les obligations avant redistribution. Les URL et la qualité des tags morphologiques doivent être vérifiées en environnement connecté. Les formes ambiguës sont acceptées si une analyse autorisée existe. L'import ne garantit pas une classification exhaustive. Pour réimporter, supprimer les fichiers JSON du volume dictionary (hors service). Les données ne sont pas incluses dans Git.

## Reverse proxy Nginx
Dans le bloc HTTPS de votre domaine :
```
location / {
 proxy_pass http://127.0.0.1:8090;
 proxy_http_version 1.1;
 proxy_set_header Host $host;
 proxy_set_header X-Forwarded-Proto $scheme;
 proxy_buffering off;
 proxy_read_timeout 3600s;
}
```
Caddy sur l'hôte : `reverse_proxy 127.0.0.1:8090`. Si Caddy est conteneurisé, connecter les services à un réseau Docker partagé et utiliser gameword:8080.

## Tests
`node test.js` (tests unitaires limités). `node --check server.js` et `node --check public/app.js`.

## Git
`git add .`, `git commit -m "Initial GameWord"`, `git branch -M main`, `git push -u origin main` (configurer origin si absent).
