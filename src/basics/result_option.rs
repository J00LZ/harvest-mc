fn foo(x: i32) -> Result<i32, String> {
    if x > 0 {
        Ok(x)
    } else {
        Err("x must be positive".to_string())
    }
}

fn main() {
    match foo(5) {
        Ok(value) => println!("Success: {}", value),
        Err(err) => println!("Error: {}", err),
    }
}