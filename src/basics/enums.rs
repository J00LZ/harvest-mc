enum Foo {
    Bar,
    Baz(i32),
    Qux { x: i32, y: i32 },
}

fn do_magic(foo: Foo) {
    match foo {
        Foo::Bar => println!("It's a Bar!"),
        Foo::Baz(value) => println!("It's a Baz with value {}", value),
        Foo::Qux { x, y } => println!("It's a Qux with x = {} and y = {}", x, y),
    }
}

fn main() {
    let a = Foo::Bar;
    let b = Foo::Baz(42);
    let c = Foo::Qux { x: 1, y: 2 };
    do_magic(a);
    do_magic(b);
    do_magic(c);
}