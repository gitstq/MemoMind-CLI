#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🧠 MemoMind-CLI - Lightweight Local AI Memory Management Engine
轻量级本地AI记忆管理引擎 - Zero Dependencies, Privacy-First

A powerful CLI tool for managing AI conversation memories locally.
Features: semantic search, auto-tagging, conversation threading, export/import
"""

import os
import sys
import json
import re
import hashlib
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Optional, Tuple, Any
from dataclasses import dataclass, asdict
from collections import defaultdict
import math

__version__ = "1.0.0"
__author__ = "MemoMind Team"

# ============================================================================
# Data Models
# ============================================================================

@dataclass
class Memory:
    """Single memory entry"""
    id: str
    content: str
    tags: List[str]
    source: str  # 'cli', 'file', 'import'
    created_at: str
    updated_at: str
    access_count: int
    last_accessed: Optional[str]
    metadata: Dict[str, Any]
    
    def to_dict(self) -> Dict:
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Memory':
        return cls(**data)

@dataclass
class Conversation:
    """Conversation thread"""
    id: str
    title: str
    memories: List[str]  # List of memory IDs
    created_at: str
    updated_at: str
    metadata: Dict[str, Any]

# ============================================================================
# TF-IDF Search Engine (Zero Dependencies)
# ============================================================================

class TFIDFSearch:
    """Lightweight TF-IDF based semantic search engine"""
    
    def __init__(self):
        self.documents: Dict[str, str] = {}
        self.term_freq: Dict[str, Dict[str, int]] = {}
        self.doc_freq: Dict[str, int] = {}
        self.idf: Dict[str, float] = {}
        self.doc_count = 0
    
    def _tokenize(self, text: str) -> List[str]:
        """Simple tokenization with Chinese support"""
        # Convert to lowercase for English
        text = text.lower()
        # Extract words (English) and characters (Chinese)
        tokens = []
        
        # English words
        words = re.findall(r'[a-z]+', text)
        tokens.extend(words)
        
        # Chinese characters
        chinese_chars = re.findall(r'[\u4e00-\u9fff]', text)
        tokens.extend(chinese_chars)
        
        # Numbers
        numbers = re.findall(r'\d+', text)
        tokens.extend(numbers)
        
        return tokens
    
    def _compute_tf(self, tokens: List[str]) -> Dict[str, float]:
        """Compute term frequency"""
        tf = defaultdict(int)
        for token in tokens:
            tf[token] += 1
        
        # Normalize
        total = len(tokens)
        if total > 0:
            for term in tf:
                tf[term] = tf[term] / total
        
        return dict(tf)
    
    def add_document(self, doc_id: str, content: str):
        """Add a document to the index"""
        self.documents[doc_id] = content
        tokens = self._tokenize(content)
        tf = self._compute_tf(tokens)
        self.term_freq[doc_id] = tf
        
        # Update document frequency
        for term in set(tokens):
            self.doc_freq[term] = self.doc_freq.get(term, 0) + 1
        
        self.doc_count += 1
        self._update_idf()
    
    def _update_idf(self):
        """Update IDF scores"""
        for term, df in self.doc_freq.items():
            self.idf[term] = math.log((self.doc_count + 1) / (df + 1)) + 1
    
    def search(self, query: str, top_k: int = 10) -> List[Tuple[str, float]]:
        """Search documents by query"""
        if not self.documents:
            return []
        
        query_tokens = self._tokenize(query)
        query_tf = self._compute_tf(query_tokens)
        
        scores = {}
        for doc_id, doc_tf in self.term_freq.items():
            score = 0.0
            for term, qtf in query_tf.items():
                if term in doc_tf and term in self.idf:
                    score += qtf * doc_tf[term] * (self.idf[term] ** 2)
            
            if score > 0:
                scores[doc_id] = score
        
        # Sort by score
        sorted_results = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        return sorted_results[:top_k]
    
    def remove_document(self, doc_id: str):
        """Remove a document from the index"""
        if doc_id not in self.documents:
            return
        
        # Update document frequency
        tokens = set(self._tokenize(self.documents[doc_id]))
        for term in tokens:
            if term in self.doc_freq:
                self.doc_freq[term] -= 1
                if self.doc_freq[term] <= 0:
                    del self.doc_freq[term]
                    if term in self.idf:
                        del self.idf[term]
        
        del self.documents[doc_id]
        del self.term_freq[doc_id]
        self.doc_count -= 1
        self._update_idf()

# ============================================================================
# Auto-Tagging Engine
# ============================================================================

class AutoTagger:
    """Intelligent auto-tagging based on content analysis"""
    
    # Predefined tag categories
    TAG_PATTERNS = {
        'code': [
            r'\b(def|class|function|import|from|return|if|else|for|while)\b',
            r'[\{\}\(\)\[\];]',
            r'\b(python|javascript|java|cpp|go|rust|typescript)\b',
        ],
        'ai': [
            r'\b(ai|ml|model|llm|gpt|claude|neural|training|inference|embedding)\b',
            r'\b(机器学习|深度学习|人工智能|神经网络|模型)\b',
        ],
        'database': [
            r'\b(sql|database|query|table|schema|index|migration)\b',
            r'\b(mysql|postgresql|mongodb|redis|sqlite)\b',
        ],
        'api': [
            r'\b(api|rest|graphql|endpoint|request|response|json|http)\b',
            r'\b(get|post|put|delete|patch)\b',
        ],
        'devops': [
            r'\b(docker|kubernetes|k8s|ci/cd|pipeline|deploy|server)\b',
            r'\b(aws|azure|gcp|cloud)\b',
        ],
        'design': [
            r'\b(ui|ux|design|css|html|frontend|component|layout)\b',
            r'\b(界面|设计|样式|布局)\b',
        ],
        'bug': [
            r'\b(bug|error|exception|fix|issue|crash|debug)\b',
            r'\b(错误|异常|修复|问题|调试)\b',
        ],
        'feature': [
            r'\b(feature|implement|add|new|enhancement|improve)\b',
            r'\b(功能|实现|新增|特性|改进)\b',
        ],
        'meeting': [
            r'\b(meeting|discuss|review|sync|standup|call)\b',
            r'\b(会议|讨论|评审|同步|沟通)\b',
        ],
        'idea': [
            r'\b(idea|think|consider|maybe|perhaps|could|would)\b',
            r'\b(想法|思考|考虑|或许|可能)\b',
        ],
    }
    
    @classmethod
    def extract_tags(cls, content: str) -> List[str]:
        """Extract tags from content"""
        content_lower = content.lower()
        tags = []
        
        for tag, patterns in cls.TAG_PATTERNS.items():
            for pattern in patterns:
                if re.search(pattern, content_lower):
                    tags.append(tag)
                    break
        
        # Extract potential custom tags (hashtag style)
        custom_tags = re.findall(r'#(\w+)', content)
        tags.extend(custom_tags)
        
        # Extract mentions
        mentions = re.findall(r'@(\w+)', content)
        tags.extend([f'@{m}' for m in mentions])
        
        return list(set(tags))

# ============================================================================
# Storage Backend
# ============================================================================

class MemoryStore:
    """SQLite-based memory storage"""
    
    def __init__(self, db_path: str):
        self.db_path = db_path
        self._init_db()
    
    def _init_db(self):
        """Initialize database schema"""
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS memories (
                    id TEXT PRIMARY KEY,
                    content TEXT NOT NULL,
                    tags TEXT,
                    source TEXT,
                    created_at TEXT,
                    updated_at TEXT,
                    access_count INTEGER DEFAULT 0,
                    last_accessed TEXT,
                    metadata TEXT
                )
            """)
            
            conn.execute("""
                CREATE TABLE IF NOT EXISTS conversations (
                    id TEXT PRIMARY KEY,
                    title TEXT,
                    memories TEXT,
                    created_at TEXT,
                    updated_at TEXT,
                    metadata TEXT
                )
            """)
            
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_memories_tags ON memories(tags)
            """)
            
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_memories_created ON memories(created_at)
            """)
            
            conn.commit()
    
    def add_memory(self, memory: Memory) -> bool:
        """Add a new memory"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                conn.execute(
                    """INSERT INTO memories 
                       (id, content, tags, source, created_at, updated_at, 
                        access_count, last_accessed, metadata)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                    (
                        memory.id,
                        memory.content,
                        json.dumps(memory.tags),
                        memory.source,
                        memory.created_at,
                        memory.updated_at,
                        memory.access_count,
                        memory.last_accessed,
                        json.dumps(memory.metadata)
                    )
                )
                conn.commit()
                return True
        except sqlite3.IntegrityError:
            return False
    
    def get_memory(self, memory_id: str) -> Optional[Memory]:
        """Get a memory by ID"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                "SELECT * FROM memories WHERE id = ?",
                (memory_id,)
            )
            row = cursor.fetchone()
            
            if row:
                return self._row_to_memory(row)
            return None
    
    def update_memory(self, memory: Memory) -> bool:
        """Update an existing memory"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                conn.execute(
                    """UPDATE memories SET
                        content = ?, tags = ?, updated_at = ?,
                        access_count = ?, last_accessed = ?, metadata = ?
                       WHERE id = ?""",
                    (
                        memory.content,
                        json.dumps(memory.tags),
                        memory.updated_at,
                        memory.access_count,
                        memory.last_accessed,
                        json.dumps(memory.metadata),
                        memory.id
                    )
                )
                conn.commit()
                return True
        except Exception:
            return False
    
    def delete_memory(self, memory_id: str) -> bool:
        """Delete a memory"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                conn.execute("DELETE FROM memories WHERE id = ?", (memory_id,))
                conn.commit()
                return True
        except Exception:
            return False
    
    def get_all_memories(self) -> List[Memory]:
        """Get all memories"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("SELECT * FROM memories ORDER BY created_at DESC")
            return [self._row_to_memory(row) for row in cursor.fetchall()]
    
    def search_by_tag(self, tag: str) -> List[Memory]:
        """Search memories by tag"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                "SELECT * FROM memories WHERE tags LIKE ? ORDER BY created_at DESC",
                (f'%"{tag}"%',)
            )
            return [self._row_to_memory(row) for row in cursor.fetchall()]
    
    def get_stats(self) -> Dict:
        """Get storage statistics"""
        with sqlite3.connect(self.db_path) as conn:
            # Total memories
            cursor = conn.execute("SELECT COUNT(*) FROM memories")
            total = cursor.fetchone()[0]
            
            # Memories by source
            cursor = conn.execute(
                "SELECT source, COUNT(*) FROM memories GROUP BY source"
            )
            by_source = dict(cursor.fetchall())
            
            # Memories by date (last 7 days)
            week_ago = (datetime.now() - timedelta(days=7)).isoformat()
            cursor = conn.execute(
                "SELECT COUNT(*) FROM memories WHERE created_at > ?",
                (week_ago,)
            )
            recent = cursor.fetchone()[0]
            
            return {
                'total_memories': total,
                'by_source': by_source,
                'recent_7days': recent
            }
    
    def _row_to_memory(self, row: tuple) -> Memory:
        """Convert database row to Memory object"""
        return Memory(
            id=row[0],
            content=row[1],
            tags=json.loads(row[2]) if row[2] else [],
            source=row[3],
            created_at=row[4],
            updated_at=row[5],
            access_count=row[6],
            last_accessed=row[7],
            metadata=json.loads(row[8]) if row[8] else {}
        )

# ============================================================================
# Main MemoMind Engine
# ============================================================================

class MemoMind:
    """Main MemoMind engine"""
    
    def __init__(self, data_dir: Optional[str] = None):
        if data_dir is None:
            data_dir = os.path.expanduser("~/.memomind")
        
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        self.store = MemoryStore(str(self.data_dir / "memories.db"))
        self.search_engine = TFIDFSearch()
        self._rebuild_index()
    
    def _rebuild_index(self):
        """Rebuild search index from database"""
        memories = self.store.get_all_memories()
        for memory in memories:
            self.search_engine.add_document(memory.id, memory.content)
    
    def add_memory(self, content: str, tags: Optional[List[str]] = None, 
                   source: str = "cli", metadata: Optional[Dict] = None) -> Memory:
        """Add a new memory"""
        # Generate ID
        memory_id = hashlib.md5(
            f"{content}{datetime.now().isoformat()}".encode()
        ).hexdigest()[:12]
        
        # Auto-extract tags if not provided
        if tags is None:
            tags = AutoTagger.extract_tags(content)
        
        now = datetime.now().isoformat()
        
        memory = Memory(
            id=memory_id,
            content=content,
            tags=tags,
            source=source,
            created_at=now,
            updated_at=now,
            access_count=0,
            last_accessed=None,
            metadata=metadata or {}
        )
        
        if self.store.add_memory(memory):
            self.search_engine.add_document(memory_id, content)
            return memory
        else:
            raise Exception("Failed to add memory")
    
    def search(self, query: str, top_k: int = 10) -> List[Tuple[Memory, float]]:
        """Search memories"""
        results = self.search_engine.search(query, top_k)
        
        memories_with_scores = []
        for memory_id, score in results:
            memory = self.store.get_memory(memory_id)
            if memory:
                # Update access stats
                memory.access_count += 1
                memory.last_accessed = datetime.now().isoformat()
                self.store.update_memory(memory)
                memories_with_scores.append((memory, score))
        
        return memories_with_scores
    
    def get_memory(self, memory_id: str) -> Optional[Memory]:
        """Get a specific memory"""
        memory = self.store.get_memory(memory_id)
        if memory:
            memory.access_count += 1
            memory.last_accessed = datetime.now().isoformat()
            self.store.update_memory(memory)
        return memory
    
    def delete_memory(self, memory_id: str) -> bool:
        """Delete a memory"""
        if self.store.delete_memory(memory_id):
            self.search_engine.remove_document(memory_id)
            return True
        return False
    
    def list_memories(self, tag: Optional[str] = None, limit: int = 50) -> List[Memory]:
        """List memories, optionally filtered by tag"""
        if tag:
            return self.store.search_by_tag(tag)[:limit]
        else:
            return self.store.get_all_memories()[:limit]
    
    def get_stats(self) -> Dict:
        """Get memory statistics"""
        return self.store.get_stats()
    
    def export_memories(self, filepath: str, format: str = "json"):
        """Export memories to file"""
        memories = self.store.get_all_memories()
        data = [m.to_dict() for m in memories]
        
        if format == "json":
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        elif format == "md":
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write("# MemoMind Export\n\n")
                for m in memories:
                    f.write(f"## {m.id}\n")
                    f.write(f"**Created:** {m.created_at}\n")
                    f.write(f"**Tags:** {', '.join(m.tags)}\n\n")
                    f.write(f"{m.content}\n\n---\n\n")
    
    def import_memories(self, filepath: str) -> int:
        """Import memories from file"""
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        count = 0
        for item in data:
            try:
                memory = Memory.from_dict(item)
                memory.id = hashlib.md5(
                    f"{memory.content}{datetime.now().isoformat()}{count}".encode()
                ).hexdigest()[:12]
                if self.store.add_memory(memory):
                    self.search_engine.add_document(memory.id, memory.content)
                    count += 1
            except Exception:
                continue
        
        return count

# ============================================================================
# CLI Interface
# ============================================================================

def print_banner():
    """Print welcome banner"""
    banner = """
╭────────────────────────────────────────────╮
│  🧠 MemoMind-CLI v1.0.0                    │
│  Lightweight Local AI Memory Engine        │
╰────────────────────────────────────────────╯
    """
    print(banner)

def print_help():
    """Print help information"""
    help_text = """
📖 Commands:
  add <content>        Add a new memory
  search <query>       Search memories
  list [tag]           List memories (optionally filtered by tag)
  show <id>            Show memory details
  delete <id>          Delete a memory
  stats                Show statistics
  export <file>        Export memories to JSON/Markdown
  import <file>        Import memories from JSON
  help                 Show this help
  quit                 Exit

💡 Tips:
  - Use #tag syntax in content for custom tags
  - Use @mention for people/things
  - Search supports natural language queries
    """
    print(help_text)

def format_memory(memory: Memory, show_content: bool = True) -> str:
    """Format memory for display"""
    lines = [
        f"📝 ID: {memory.id}",
        f"🏷️  Tags: {', '.join(memory.tags) if memory.tags else 'None'}",
        f"📅 Created: {memory.created_at[:19]}",
        f"👁️  Accessed: {memory.access_count} times",
    ]
    
    if show_content:
        lines.append(f"\n💭 Content:\n{memory.content}")
    
    return "\n".join(lines)

def interactive_cli():
    """Run interactive CLI"""
    print_banner()
    
    mind = MemoMind()
    
    print("✅ Memory engine initialized!")
    print("Type 'help' for commands, 'quit' to exit\n")
    
    while True:
        try:
            command = input("🧠 memomind> ").strip()
            
            if not command:
                continue
            
            parts = command.split(maxsplit=1)
            cmd = parts[0].lower()
            arg = parts[1] if len(parts) > 1 else ""
            
            if cmd == "quit" or cmd == "exit":
                print("👋 Goodbye!")
                break
            
            elif cmd == "help":
                print_help()
            
            elif cmd == "add":
                if not arg:
                    print("❌ Usage: add <content>")
                    continue
                
                memory = mind.add_memory(arg)
                print(f"✅ Memory added! ID: {memory.id}")
                print(f"🏷️  Auto-tags: {', '.join(memory.tags)}")
            
            elif cmd == "search":
                if not arg:
                    print("❌ Usage: search <query>")
                    continue
                
                results = mind.search(arg)
                if not results:
                    print("🔍 No memories found")
                else:
                    print(f"🔍 Found {len(results)} memories:\n")
                    for memory, score in results:
                        print(format_memory(memory, show_content=False))
                        print(f"⭐ Relevance: {score:.3f}")
                        print("─" * 40)
            
            elif cmd == "list":
                memories = mind.list_memories(tag=arg if arg else None)
                if not memories:
                    print("📭 No memories found")
                else:
                    print(f"📋 {len(memories)} memories:\n")
                    for memory in memories:
                        preview = memory.content[:60] + "..." if len(memory.content) > 60 else memory.content
                        print(f"📝 {memory.id} | {preview}")
                        print(f"   🏷️  {', '.join(memory.tags[:5])}")
                        print()
            
            elif cmd == "show":
                if not arg:
                    print("❌ Usage: show <id>")
                    continue
                
                memory = mind.get_memory(arg)
                if memory:
                    print(format_memory(memory))
                else:
                    print(f"❌ Memory not found: {arg}")
            
            elif cmd == "delete":
                if not arg:
                    print("❌ Usage: delete <id>")
                    continue
                
                if mind.delete_memory(arg):
                    print(f"✅ Memory deleted: {arg}")
                else:
                    print(f"❌ Memory not found: {arg}")
            
            elif cmd == "stats":
                stats = mind.get_stats()
                print("📊 Statistics:")
                print(f"  Total memories: {stats['total_memories']}")
                print(f"  Recent (7 days): {stats['recent_7days']}")
                print("  By source:")
                for source, count in stats['by_source'].items():
                    print(f"    - {source}: {count}")
            
            elif cmd == "export":
                if not arg:
                    print("❌ Usage: export <filepath>")
                    continue
                
                fmt = "md" if arg.endswith(".md") else "json"
                mind.export_memories(arg, fmt)
                print(f"✅ Exported to: {arg}")
            
            elif cmd == "import":
                if not arg:
                    print("❌ Usage: import <filepath>")
                    continue
                
                count = mind.import_memories(arg)
                print(f"✅ Imported {count} memories")
            
            else:
                print(f"❓ Unknown command: {cmd}")
                print("Type 'help' for available commands")
        
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

def main():
    """Main entry point"""
    if len(sys.argv) > 1:
        # Command mode
        cmd = sys.argv[1]
        args = sys.argv[2:]
        
        mind = MemoMind()
        
        if cmd == "add":
            content = " ".join(args)
            memory = mind.add_memory(content)
            print(memory.id)
        
        elif cmd == "search":
            query = " ".join(args)
            results = mind.search(query)
            for memory, score in results:
                print(f"{memory.id}\t{score:.3f}\t{memory.content[:100]}")
        
        elif cmd == "list":
            tag = args[0] if args else None
            memories = mind.list_memories(tag=tag)
            for memory in memories:
                print(f"{memory.id}\t{memory.created_at[:10]}\t{memory.content[:50]}")
        
        elif cmd == "stats":
            stats = mind.get_stats()
            print(json.dumps(stats, indent=2))
        
        else:
            print(f"Unknown command: {cmd}")
            sys.exit(1)
    else:
        # Interactive mode
        interactive_cli()

if __name__ == "__main__":
    main()
