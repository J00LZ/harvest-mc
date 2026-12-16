// This makes a new trait called Foo
trait Foo {
    fn do_foo(&self);
}

struct Bar {
    x: i32
}

// and here we say that the struct bar implements Foo
impl Foo for Bar {
    fn do_foo(&self) {
        println!("{}", self.x);
    }
}

// and here we have a function that uses anything that implements Foo
fn use_foo(foo: impl Foo) {
    foo.do_foo();
}

fn main() {
    let bar = Bar {x: 41 };
    use_foo(bar);
}