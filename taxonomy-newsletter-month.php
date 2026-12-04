<?php 
    get_header(); 
    
    $queried_object = get_queried_object();
?>

<style>
    
    .fresh-newsletter-area{
        padding: 60px 0px;
    }



    .mysidebar{
        padding: 0px 20px;
    }

    .mysidebar h3 {
        font-size: 18px;
        font-weight: 600;
        color: #FFFFFF;
        background: #0074bc;
        padding: 10px 15px 10px 15px;
        border-radius: 10px 10px 0px 0px;
    }

    .newsletter-widget{
        margin-bottom: 30px;
    }

    .mysidebar .mywidget-menu{
        background:#f2f8fc;
        padding: 0px;
    }

    .mysidebar .mywidget-menu li{
        border-bottom:1px solid #bfbfbf;
        padding: 10px 15px 10px 15px;
    }

    .mysidebar .mywidget-menu li a{
        color: #000000;
        font-size: 15px;
    }

    .mysidebar .mywidget-menu li a::before{
        content: "";
        border: solid black;
        border-width: 0 1px 1px 0;
        display: inline-block;
        padding: 3px;
        transform: rotate(-45deg);
        -webkit-transform: rotate(-45deg);
        margin-right: 10px;
    }

    .mysidebar .mywidget-menu li a:hover{
        color:#B11116;
    }

    .newsletter-listing{
        border-bottom:1px solid #ccc;
        padding-bottom: 30px;
        margin-bottom: 30px;
    }

    .newsletter-listing:last-child{
        border-bottom:0px solid #ccc;
        padding-bottom: 0px;
        margin-bottom: 0px;
    }

    .newsletter-listing .imageblock img{
        width: 100%;
    }

    .newsletter-listing .contextblock{
        padding-left: 30px;
    }

    .newsletter-listing .contextblock h3{
        margin-bottom: 16px;
    }

    .authorbox{
        background:#f2f8fc;
        padding:30px 30px;
        text-align:center;
        border-radius:10px;
	}

	.authorbox img{
        width: 180px;
    	height: 180px;
    	object-fit: cover;
    	border-radius: 50%;
    	border: 6px solid #0074bc;
	}

    .authorbox .nameauthor{
        background: none;
    	color: #000;
    	font-size: 22px;
        padding-bottom:0;
	}

	.authorbox .desg{
        background: none;
    	color: #000;
    	font-size: 16px;
        text-align:center!important;
	}
    .newsletter-listing .col-md-8{
        background-color: #fafafa;;
    }
    .contextblock {
        padding: 30px 20px 10px;
    }
    .authorbox{
        display: flex;
        align-items: center;
        justify-content: space-evenly;
        background: #f2f8fc;
        padding: 20px 10px;
        text-align: center;
        border-radius: 10px;
    }
    .authorbox img {
    width: 100px;
    height: 100px;
    object-fit: cover;
    border-radius: 50%;
    border: 6px solid #0074bc;
}


    @media (max-width:767px){
        .newsletter-listing .imageblock img{
            margin-bottom: 20px;
        }

        .newsletter-listing .contextblock {
            padding-left: 0px;
        }

        .mysidebar {
            padding: 0px 0px;
            margin-top: 30px;
        }
        .contextblock h3{
            padding: 0px 20px;
        }
        .contextblock p{
            padding: 0px 20px;
        }
        .back-btn{
            padding: 20px;
            box-shadow: rgb(97 97 126 / 20%) 0px 7px 29px 0px;
        }
    }

</style>

<section class="breadcrump">
    <div class="container">
        <ul>
            <li>
                <a href="<?= site_url() ?>">Home</a>
            </li>
            <li>
                <i class="fa-solid fa-angles-right"></i>
            </li>
            <li class="active">
                <a href="<?= site_url() ?>/blog/">Blogs</a>
            </li> 
            <li>
                <i class="fa-solid fa-angles-right"></i>
            </li>
            <li class="breadcrumb-item active" aria-current="page">
                <?php echo $queried_object->name; ?>
            </li>       
        </ul>
    </div>
</section>

<?php 
    // $args = array(
    //     'post_type' => 'our-newsletter',
    //     'tax_query' => array(
    //         array(
    //             'taxonomy' => 'newsletter-month',
    //             'field' => 'term_id',
    //             'terms' => 'bob',
    //         ),
    //     ),
    // );
        
    // $the_query = new WP_Query( $args );
?>

<div class="fresh-newsletter-area">
    <div class="container">
        <div class="row">

            <div class="col-md-8">

                <?php if ( have_posts() ) : while ( have_posts() ) : the_post();

                    $image = wp_get_attachment_image_src( get_post_thumbnail_id( $post->ID ), 'full' );
                ?>

                    <div class="newsletter-listing singleitem">
                        <div class="row">
                            <div class="col-md-4">
                                <div class="imageblock">
                                    <img src="<?php echo $image[0]; ?>" alt="<?php echo get_the_title(); ?>" width="100%">
                                </div>
                            </div>
                            <div class="col-md-8">
                                <div class="contextblock">
                                    <h3><?php echo get_the_title(); ?></h3>
                                    <p><?php echo get_the_excerpt(); ?></p>
                                    <div class="back-btn">
                                        <a href="<?php echo get_permalink(); ?>" class="readmore">Read More</a>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>

                <?php endwhile; endif; ?>

            </div>

            <div class="col-md-4">
                <div class="mysidebar">
                    <div class="newsletter-widget">
                            <div class="authorbox">
                            	<a href="#">
                                    <img src="/wp-content/uploads/elementor/thumbs/Dr-Sudhir-Rawal-8-1-qpvyt0m9iq03wiqxqyxdldwzdluuba14rc4mvfjdlc.jpg" alt="" width="100%">
                            	</a>
                                <a href="#"><h3 class="nameauthor">Author Name</h3>
                                    <p class="desg">Designation</p></a>
                            </div>
                             <div class="authorbox">
                                <a href="#">
                                    <img src="/wp-content/uploads/elementor/thumbs/Dr-Sudhir-Rawal-8-1-qpvyt0m9iq03wiqxqyxdldwzdluuba14rc4mvfjdlc.jpg" alt="" width="100%">
                                </a>
                                <a href="#"><h3 class="nameauthor">Author Name</h3>
                                    <p class="desg">Designation</p></a>
                            </div>
                     </div>
                    <div class="newsletter-widget">
                        <h3>Newsletter By Year</h3>
                        <ul class="mywidget-menu">
                            <li><a href="#">2024</a></li>
                            <li><a href="#">2023</a></li>
                            <li><a href="#">2022</a></li>
                            <li><a href="#">2021</a></li>
                            <li><a href="#">2020</a></li>
                            <li><a href="#">2019</a></li>
                        </ul>
                    </div>

                    <div class="newsletter-widget">
                        <h3>Newsletter By Author</h3>
                        <ul class="mywidget-menu">
                            <li><a href="#">Dr. D. C. Doval</a></li>
                            <li><a href="#">Dr. Gauri Kapoor</a></li>
                            <li><a href="#">Dr. Anuraag Mehta</a></li>
                            <li><a href="#">Dr. Rajiv Chawla</a></li>
                            <li><a href="#">Dr. Sunil Kumar Puri</a></li>
                            <li><a href="#">Dr. P. S. Choudhury</a></li>
                            <li><a href="#">Dr. Vineet Talwa</a></li>
                            <li><a href="#">Dr. Munish Gairola</a></li>
                        </ul>
                    </div>
                </div>
            </div>

        </div>
    </div>
</div>


<?php get_footer(); ?>