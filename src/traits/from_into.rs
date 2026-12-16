#[derive(Debug)]
struct A { x: i32 }

#[derive(Debug)]
struct B { y: i32 }

impl From<A> for B {
    fn from(a: A) -> Self {
        B { y: a.x }
    }
}

fn main() {
    let a = A { x: 42 };
    println!("{:?}", a);
    let b: B = a.into();
    println!("{:?}", b);
}