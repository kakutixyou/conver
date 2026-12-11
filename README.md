# conver
集まる、変換するという意味
To-Cooking/
├── backend/
│   ├── engine/
│   │   ├── KnowledgeRouter.py
│   │   └── KnowledgeLoader.py
│   │
│   ├── knowledge/
│   │   └── recipes/
│   │
│   └── api/
│       ├── ai_server.py          ★課題
│       ├── routers/
│       │   └── routes_knowledge.py ★課題
│       │
│       └── services/
│           ├── handlers/
│           │   ├── ChatHandler.py ★課題
│           │   └── ConversionJsonHandler.py
│           │
│           ├── manager/
│           │   ├── KnowledgeManager.py
│           │   └── KnowledgeRoutesManager.py
│           │
│           └── tools/
│               └── knowledge/
│                   └── knowledge_formatter.py
│
└── frontend/
    └── src/
        └── components/
            ├── AiChatPanel.tsx       ★課題
            ├── AiChatMessageList.tsx ★接続課題
            └── knowledge/
                └── KnowledgeEditor.tsx
