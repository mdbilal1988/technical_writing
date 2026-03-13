for i in {1..5}; do
    cp formula_v${i}.py formula.py
    echo "--- Version $i ---"
    python test.py
done
