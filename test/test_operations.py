from src.math_operations import add , sub,mul ,divide

def test_add():
    assert add(2,3)==5
    assert add(-1,1)==0
    assert add(8,8)==16
    assert add(10,21)==31

def test_sub():
    assert sub(3,1)==2
    assert sub(3,4)==-1
    assert sub(7,6)==1
    assert sub(2,5)==-3

def test_mul():
    assert mul(3,4)==12
    assert mul(5,10)==50
    assert mul(12,2)==24
    assert mul(7,5)==35

def test_divide():
    assert divide(12,6)==2
    assert divide(9,3)==3
    assert divide(18,6)==3
    assert divide(81,9)==9 