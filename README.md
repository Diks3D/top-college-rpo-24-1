Create Project folder
```commandline
mkdir top-college-rpo-24-1
cd top-college-rpo-24-1
```

Clone git repo:
```commandline
git clone git@gitflic.ru:diks3d/top-college-rpo-24-1.git .
```

Install UV manager
```ps
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```
Or:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Sync Python modules:
```commandline
uv sync
```

Add and populate .env file

