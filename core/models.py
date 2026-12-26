from dataclasses import dataclass, field
from typing import List

@dataclass
class Course:
    id: str
    name: str
    abbr: str
    body: str
    jurisdiction: str
    category: str
    aliases: List[str] = field(default_factory=list)
    @classmethod
    def from_dict(cls, d):
        return cls(id=d["id"], name=d["name"], abbr=d["abbr"], body=d["body"],
                   jurisdiction=d["jurisdiction"], category=d["category"],
                   aliases=d.get("aliases", []))
