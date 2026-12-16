unsafe fn get_first(v: &[i32]) -> i32 {
    unsafe {
        *v.get_unchecked(0)
    }
}

fn main() {
    let v = vec![1, 2, 3];
    let first = unsafe { get_first(&v) };
    println!("The first element is {}", first);
}