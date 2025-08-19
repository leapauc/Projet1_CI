# #4 Step 1

## 4.2.1

Creation of Dockerfile to get jenkins and python

```
docker build -t jenkins-python .
docker run -d -p 8080:8080 -p 50000:50000 -v jenkins_home:/var/jenkins_home --name jenkins-python jenkins-python
```

## 4.2.7

Due to PEP 668, using pip install directly outside of a virtual environment (venv) is now prevented to avoid breaking the system Python. Debian and Ubuntu have implemented this restriction.

Therefore, the following code needs to be modified from:

```
echo "--- Installation des dépendances Python ---"
pip install -r requirements.txt
```

to

```
echo "--- Setting up Python virtual environment ---"
python3 -m venv venv

echo "--- Activating virtual environment ---"
. venv/bin/activate

echo "--- Installing Python dependencies ---"
pip install -r requirements.txt
```

# #5 Step 2

Just follow the instruction in the .pdf document

# #6 Step 3

To test the site, we need to create a index.html file.

# #7 Step 4

Just follow the instruction in the .pdf document.

# #8 Step 5
