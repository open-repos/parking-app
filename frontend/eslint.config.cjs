module.exports = {
  // Utilise vue-eslint-parser pour pouvoir analyser les fichiers .vue
  parser: 'vue-eslint-parser',
  parserOptions: {
    // Pour le contenu des balises <script lang="ts">, on utilise le parser TypeScript
    parser: require('@typescript-eslint/parser'),
    ecmaVersion: 2020,
    sourceType: 'module'
  },
  // Déclare les plugins utilisés dans ce projet
  plugins: [
    '@typescript-eslint',
    'vue'
  ],
  // Étend les configurations recommandées pour ESLint, Vue, TypeScript et Prettier
  extends: [
    'eslint:recommended',
    'plugin:vue/vue3-recommended',          
    'plugin:@typescript-eslint/recommended',
    'plugin:prettier/recommended'             // Intègre Prettier et désactive les règles potentiellement en conflit
  ],
  rules: {
    // Exemple : signale une erreur si le formatage ne correspond pas aux règles Prettier.
    'prettier/prettier': ['error', { endOfLine: 'auto' }],
  },
  ignorePatterns: [
    'node_modules/',
    'dist/',
    'build/'
  ]
};
